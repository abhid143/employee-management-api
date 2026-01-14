from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_user
from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate, EmployeeOut

router = APIRouter()

@router.post("/", status_code=201)
def create_employee(data: EmployeeCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    if db.query(Employee).filter(Employee.email == data.email).first():
        raise HTTPException(status_code=400, detail="Email already exists")

    emp = Employee(**data.model_dump())
    db.add(emp)
    db.commit()
    db.refresh(emp)
    return emp

@router.get("/", response_model=list[EmployeeOut])
def list_employees(page: int = 1, department: str = None, role: str = None, db: Session = Depends(get_db), user=Depends(get_current_user)):
    q = db.query(Employee)
    if department:
        q = q.filter(Employee.department == department)
    if role:
        q = q.filter(Employee.role == role)

    return q.offset((page-1)*10).limit(10).all()

@router.get("/{id}", response_model=EmployeeOut)
def get_employee(id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    emp = db.get(Employee, id)
    if not emp:
        raise HTTPException(status_code=404, detail="Not found")
    return emp

@router.put("/{id}")
def update_employee(id: int, data: EmployeeUpdate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    emp = db.get(Employee, id)
    if not emp:
        raise HTTPException(status_code=404, detail="Not found")

    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(emp, k, v)

    db.commit()
    return emp

@router.delete("/{id}", status_code=204)
def delete_employee(id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    emp = db.get(Employee, id)
    if not emp:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(emp)
    db.commit()
