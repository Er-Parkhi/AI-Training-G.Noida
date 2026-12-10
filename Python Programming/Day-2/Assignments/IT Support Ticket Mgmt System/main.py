from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from models import SupportTicket
from schemas import TicketCreate, TicketUpdate
 
# Create application
app = FastAPI(
    title="IT Support Ticket Management System",
    version="1.0.0"
)
 
# Create database tables
Base.metadata.create_all(bind=engine)
 
# 1. CREATE TICKET
@app.post("/tickets", status_code=201)
def create_ticket(data: TicketCreate, db: Session = Depends(get_db)):
    new_ticket = SupportTicket(**data.model_dump())
    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)
 
    return new_ticket
 
# 2. GET ALL TICKETS

@app.get("/tickets")
def get_all_tickets(db: Session = Depends(get_db)):
    tickets = db.query(SupportTicket).all()
    return tickets
 
# 3. GET HIGH PRIORITY TICKETS
@app.get("/tickets/high-priority")
def get_high_priority_tickets(db: Session = Depends(get_db)):
    tickets = db.query(SupportTicket).filter(
        SupportTicket.priority == "High"
    ).all()
 
    return tickets
 
# 4. GET TICKET BY ID
@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(SupportTicket).filter(
        SupportTicket.ticket_id == ticket_id
    ).first()
    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )
 
    return ticket
 
# 5. UPDATE TICKET
@app.put("/tickets/{ticket_id}")
def update_ticket(
    ticket_id: int,
    data: TicketUpdate,
    db: Session = Depends(get_db)
):
 
    ticket = db.query(SupportTicket).filter(
        SupportTicket.ticket_id == ticket_id
    ).first()

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )
 
    ticket.status = data.status
 
    db.commit()
    db.refresh(ticket)
 
    return ticket
 
# 6. DELETE TICKET
@app.delete("/tickets/{ticket_id}")
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(SupportTicket).filter(
        SupportTicket.ticket_id == ticket_id
    ).first()
 
    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )
 
    db.delete(ticket)
    db.commit()
 
    return {
        "message": "Ticket deleted successfully"
    }
 
 
# Home route
@app.get("/")
def home():
    return {
        "message": "IT Support Ticket Management System is running"
    }

 