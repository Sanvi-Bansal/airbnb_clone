from datetime import date, timedelta
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, String, Integer, ForeignKey, Date, Float, JSON, select, event
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
from pydantic import BaseModel, Field
from pathlib import Path
import hashlib, secrets, hmac
from fastapi import Header, Depends

engine = create_engine('sqlite:///'+str(Path(__file__).with_name('airbnb.db')), connect_args={'check_same_thread':False})
@event.listens_for(engine,'connect')
def foreign_keys(conn, _):
    conn.execute('PRAGMA foreign_keys=ON')
class Base(DeclarativeBase): pass
class User(Base):
    __tablename__='users'
    id: Mapped[int]=mapped_column(primary_key=True)
    name: Mapped[str]
    role: Mapped[str]
class Credential(Base):
    __tablename__='credentials'
    user_id: Mapped[int]=mapped_column(ForeignKey('users.id'),primary_key=True)
    email: Mapped[str]=mapped_column(unique=True)
    password_hash: Mapped[str]
class LoginSession(Base):
    __tablename__='login_sessions'
    token: Mapped[str]=mapped_column(primary_key=True)
    user_id: Mapped[int]=mapped_column(ForeignKey('users.id'))
class AuthInput(BaseModel):
    email:str
    password:str=Field(min_length=8,max_length=128)
class SignupInput(AuthInput):
    name:str=Field(min_length=1,max_length=80)
    role:str='guest'
def password_hash(password,salt):
    return hashlib.pbkdf2_hmac('sha256',password.encode(),bytes.fromhex(salt),600000).hex()
def issue(s,u):
    token=secrets.token_urlsafe(32)
    s.add(LoginSession(token=hashlib.sha256(token.encode()).hexdigest(),user_id=u.id));s.commit()
    return {'token':token,'user':obj(u)}
def current_user(authorization:str=Header(default='')):
    with Session(engine) as s:
        if not authorization.startswith('Bearer '):raise HTTPException(401,'Please log in')
        row=s.get(LoginSession,hashlib.sha256(authorization[7:].encode()).hexdigest())
        if not row:raise HTTPException(401,'Please log in again')
        return row.user_id
class Listing(Base):
    __tablename__='listings'
    id: Mapped[int]=mapped_column(primary_key=True)
    host_id: Mapped[int]=mapped_column(ForeignKey('users.id'))
    title: Mapped[str]; location: Mapped[str]; description: Mapped[str]; category: Mapped[str]
    price: Mapped[int]; capacity: Mapped[int]; rating: Mapped[float]=mapped_column(default=0)
    photos: Mapped[list]=mapped_column(JSON); amenities: Mapped[list]=mapped_column(JSON)
class Booking(Base):
    __tablename__='bookings'
    id: Mapped[int]=mapped_column(primary_key=True)
    listing_id: Mapped[int]=mapped_column(ForeignKey('listings.id'))
    guest_id: Mapped[int]=mapped_column(ForeignKey('users.id'))
    start: Mapped[date]; end: Mapped[date]; guests: Mapped[int]; total: Mapped[int]
class Favorite(Base):
    __tablename__='favorites'
    user_id: Mapped[int]=mapped_column(ForeignKey('users.id'),primary_key=True)
    listing_id: Mapped[int]=mapped_column(ForeignKey('listings.id'),primary_key=True)
class Review(Base):
    __tablename__='reviews'
    id: Mapped[int]=mapped_column(primary_key=True)
    listing_id: Mapped[int]=mapped_column(ForeignKey('listings.id'))
    user_id: Mapped[int]=mapped_column(ForeignKey('users.id'))
    text: Mapped[str]; rating: Mapped[int]
class ListingInput(BaseModel):
    title:str=Field(min_length=1); location:str=Field(min_length=1); description:str=Field(min_length=1)
    category:str; price:int=Field(gt=0); capacity:int=Field(gt=0,le=30)
    photos:list[str]=Field(min_length=1); amenities:list[str]
class BookingInput(BaseModel):
    listing_id:int; start:date; end:date; guests:int=Field(gt=0)
def obj(x): return {c.name:getattr(x,c.name) for c in x.__table__.columns}
def listing(s,x): return {**obj(x),'host':s.get(User,x.host_id).name}
def get(s,model,id):
    x=s.get(model,id)
    if not x: raise HTTPException(404,'Not found')
    return x
def actor(s,id,role=None):
    u=get(s,User,id)
    if role and u.role!=role: raise HTTPException(403,'Switch to the appropriate demo account')
    return u
def overlap(s,id,start,end):
    return s.scalar(select(Booking.id).where(Booking.listing_id==id,Booking.start<end,Booking.end>start).limit(1)) is not None
def seed():
    Base.metadata.create_all(engine)
    with Session(engine) as s:
        if s.get(User,1): return
        s.add_all([User(id=1,name='Alex',role='guest'),User(id=2,name='Priya',role='host'),User(id=3,name='Sam',role='host')]);s.flush()
        photo_ids=['1600596542815-ffad4c1539a9','1449158743715-0a90ebb6d2d8','1613490493576-7fde63acd811','1600607687939-ce8a6c25118c','1510798831971-661eb04b3739','1600566753086-00f18fb6b3ea','1470770841072-f978cf4d019e','1600607687920-4e2a09cf159d','1600210492486-724fe5c67fb0','1499793983690-e29da59ef1c2','1449844908441-8829872d2607','1571896349842-33c89424de2d']
        places=[('Coastal hideaway','Goa, India','Beachfront',6500),('A-frame in the hills','Manali, India','Cabins',4800),('Private pool villa','Ubud, Bali','Amazing pools',9800),('Sunlit city apartment','Mumbai, India','City',5400),('Mountain retreat','Shimla, India','Cabins',4200),('Desert sanctuary','Jaisalmer, India','Desert',7200),('Lakeside cottage','Nainital, India','Lakefront',5600),('Modern tropical villa','Phuket, Thailand','Amazing pools',11500),('Heritage courtyard','Jaipur, India','City',3900),('Ocean view escape','Varkala, India','Beachfront',5100),('Forest cabin','Coorg, India','Cabins',4700),('Quiet island home','Maldives','Beachfront',15000)]
        for i,(title,loc,cat,price) in enumerate(places,1):
            s.add(Listing(id=i,host_id=2+i%2,title=title,location=loc,category=cat,price=price,capacity=2+i%5,rating=round(4.65+i%7*.05,2),description='Unwind in this thoughtfully designed stay with beautiful surroundings, comfortable interiors and everything you need for a memorable getaway.',photos=[f'https://images.unsplash.com/photo-{photo_ids[j%12]}?w=1000&q=80' for j in (i-1,i,i+1)],amenities=['Wifi','Kitchen','Free parking','Air conditioning']+(['Pool'] if cat=='Amazing pools' else [])))
        s.flush()
        s.add_all([Review(listing_id=i,user_id=1,text='A wonderful stay. Beautiful space and a welcoming host!',rating=5) for i in range(1,13)])
        s.add(Booking(listing_id=1,guest_id=1,start=date.today()+timedelta(days=7),end=date.today()+timedelta(days=10),guests=2,total=21060));s.commit()
@asynccontextmanager
async def lifespan(app):
    seed();yield
app=FastAPI(title='Stay marketplace API',lifespan=lifespan)
app.add_middleware(CORSMiddleware,allow_origins=['*'],allow_methods=['*'],allow_headers=['*'])
@app.get('/listings')
def browse(location:str='',category:str='',minimum:int=0,maximum:int=1000000,amenity:str='',guests:int=1,start:date|None=None,end:date|None=None,page:int=Query(1,ge=1)):
    if (start is None)!=(end is None) or (start and end<=start): raise HTTPException(422,'Choose a valid date range')
    with Session(engine) as s:
        q=select(Listing).where(Listing.location.ilike(f'%{location}%'),Listing.price>=minimum,Listing.price<=maximum,Listing.capacity>=guests).order_by(Listing.id)
        if category:q=q.where(Listing.category==category)
        rows=[x for x in s.scalars(q) if (not amenity or amenity in x.amenities) and (not start or not overlap(s,x.id,start,end))]
        return {'items':[listing(s,x) for x in rows[(page-1)*8:page*8]],'total':len(rows)}
@app.get('/listings/{id}')
def detail(id:int):
    with Session(engine) as s:
        x=get(s,Listing,id)
        return {**listing(s,x),'unavailable':[{'start':b.start,'end':b.end} for b in s.scalars(select(Booking).where(Booking.listing_id==id))],'reviews':[{**obj(r),'name':s.get(User,r.user_id).name} for r in s.scalars(select(Review).where(Review.listing_id==id))]}
@app.post('/bookings',status_code=201)
def book(data:BookingInput,user_id:int=Depends(current_user)):
    with Session(engine) as s:
        s.connection().exec_driver_sql('BEGIN IMMEDIATE')
        actor(s,user_id,'guest');x=get(s,Listing,data.listing_id)
        if data.start<date.today() or data.end<=data.start or data.guests>x.capacity: raise HTTPException(422,'Invalid dates or guest count')
        if overlap(s,x.id,data.start,data.end):raise HTTPException(409,'Dates are already booked')
        subtotal=x.price*(data.end-data.start).days
        b=Booking(**data.model_dump(),guest_id=user_id,total=subtotal+round(subtotal*.08));s.add(b);s.commit();s.refresh(b);return obj(b)
@app.get('/trips')
def trips(user_id:int=Depends(current_user)):
    with Session(engine) as s:
        actor(s,user_id,'guest');return [{**obj(b),'listing':listing(s,get(s,Listing,b.listing_id))} for b in s.scalars(select(Booking).where(Booking.guest_id==user_id))]
@app.get('/host')
def host(user_id:int=Depends(current_user)):
    with Session(engine) as s:
        actor(s,user_id,'host');return [{**listing(s,x),'bookings':[obj(b) for b in s.scalars(select(Booking).where(Booking.listing_id==x.id))]} for x in s.scalars(select(Listing).where(Listing.host_id==user_id))]
@app.post('/listings',status_code=201)
def create(data:ListingInput,user_id:int=Depends(current_user)):
    with Session(engine) as s:
        actor(s,user_id,'host');x=Listing(**data.model_dump(),host_id=user_id);s.add(x);s.commit();s.refresh(x);return listing(s,x)
@app.put('/listings/{id}')
def update(id:int,data:ListingInput,user_id:int=Depends(current_user)):
    with Session(engine) as s:
        actor(s,user_id,'host');x=get(s,Listing,id)
        if x.host_id!=user_id:raise HTTPException(403,'Not your listing')
        for k,v in data.model_dump().items():setattr(x,k,v)
        s.commit();return listing(s,x)
@app.delete('/listings/{id}')
def delete(id:int,user_id:int=Depends(current_user)):
    with Session(engine) as s:
        s.connection().exec_driver_sql('BEGIN IMMEDIATE');actor(s,user_id,'host');x=get(s,Listing,id)
        if x.host_id!=user_id:raise HTTPException(403,'Not your listing')
        if s.scalar(select(Booking.id).where(Booking.listing_id==id).limit(1)):raise HTTPException(409,'Cannot delete a listing with bookings')
        for model in (Favorite,Review):
            for row in s.scalars(select(model).where(model.listing_id==id)):s.delete(row)
        s.delete(x);s.commit();return {'ok':True}
@app.get('/favorites')
def favorites(user_id:int=Depends(current_user)):
    with Session(engine) as s:return [listing(s,get(s,Listing,f.listing_id)) for f in s.scalars(select(Favorite).where(Favorite.user_id==user_id))]
@app.post('/favorites/{id}')
def favorite(id:int,user_id:int=Depends(current_user)):
    with Session(engine) as s:
        actor(s,user_id);get(s,Listing,id);f=s.get(Favorite,(user_id,id))
        if f:s.delete(f)
        else:s.add(Favorite(user_id=user_id,listing_id=id))
        s.commit();return {'saved':not bool(f)}

@app.post('/auth/signup',status_code=201)
def signup(data:SignupInput):
    email=data.email.strip().lower()
    if '@' not in email or not data.name.strip() or data.role not in ('guest','host'):raise HTTPException(422,'Invalid account details')
    with Session(engine) as s:
        s.connection().exec_driver_sql('BEGIN IMMEDIATE')
        if s.scalar(select(Credential).where(Credential.email==email)):raise HTTPException(409,'Email already registered')
        u=User(name=data.name.strip(),role=data.role);s.add(u);s.flush()
        salt=secrets.token_hex(16);s.add(Credential(user_id=u.id,email=email,password_hash=salt+':'+password_hash(data.password,salt)))
        return issue(s,u)
@app.post('/auth/login')
def login(data:AuthInput):
    with Session(engine) as s:
        c=s.scalar(select(Credential).where(Credential.email==data.email.strip().lower()))
        if not c:raise HTTPException(401,'Invalid email or password')
        salt,digest=c.password_hash.split(':')
        if not hmac.compare_digest(digest,password_hash(data.password,salt)):raise HTTPException(401,'Invalid email or password')
        return issue(s,get(s,User,c.user_id))
@app.get('/auth/me')
def me(user_id:int=Depends(current_user)):
    with Session(engine) as s:return obj(get(s,User,user_id))
@app.post('/auth/logout')
def logout(authorization:str=Header(default='')):
    with Session(engine) as s:
        row=s.get(LoginSession,hashlib.sha256(authorization[7:].encode()).hexdigest())
        if row:s.delete(row);s.commit()
    return {'ok':True}
@app.post('/auth/demo/{role}')
def demo(role:str):
    if role not in ('guest','host'):raise HTTPException(422,'Invalid role')
    with Session(engine) as s:return issue(s,get(s,User,1 if role=='guest' else 2))
