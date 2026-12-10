
#====================================
# HOSPITAL MANAGEMENT SYSTEM PROJECT
#====================================

from dataclasses import dataclass, field
from typing import List, Dict 

#*---------Base Classes --------------
@dataclass
class Person:
    Person_id: str
    name: str
    age: int
    phone: str
    
    def display_info(self) -> None:
        print(f"[{self.Person_id}] {self.name}, Age: {self.age}, Phone: {self.phone}")

#*---------Child Class (Doctor) --------------
@dataclass
class Doctor(Person):
    specialization: str
    __available_slots: List[str] = field(default_factory=list, repr=False)


    @staticmethod
    def is_valid_slot(slot: str) -> bool:
        # HH:MM format validation
        if len(slot) != 5 or slot[2] != ':':
            return False
        
        
        hours, minutes = slot.split(':')
        if not (hours.isdigit() and minutes.isdigit()):
            return False
        

        hours, minutes = int(hours), int(minutes)
        return 0 <= hours < 24 and 0 <= minutes < 60
    

    def get_slots(self) -> List[str]:
        return list(self.__available_slots) 
    
    def add_slot(self, slot: str) -> None:
        if not Doctor.is_valid_slot(slot):
            print("Invalid slot format. Use HH:MM format.")
            return
        
        if slot in self.__available_slots:
            print("Slot already exists.")
            return
        
        self.__available_slots.append(slot) 
        self.__available_slots.sort() 
        print("Slot added successfully.") # Keep slots sorted

    def book_slot(self, slot: str) -> bool:
        if slot in self.__available_slots:
            self.__available_slots.remove(slot) 
            return True
        return False
    
    def display_doctor(self) -> None:
        self.display_info()
        print(f"Specialization: {self.specialization}")
        print(f"Available Slots: ", self.get_slots()) 

    
    #*---------Child Class (Patient) --------------

@dataclass
class Patient(Person):
    __medical_history: List[dict] = field(default_factory=list, repr=False)
    appointments: List[str] = field(default_factory=list, repr=False)

    def add_medical_history(self, record: dict) -> None:
        if "date" not in record or "issue" not in record:
            print("Record must contain 'date' and 'issue' keys.")
            return

        self.__medical_history.append(record)
        print("Medical record added successfully.")

    def get_history(self) -> List[dict]:
        return list(self.__medical_history)

    def display_patient(self) -> None:
        self.display_info()
        print("Appointments:", self.appointments)


#*--------- Appointment--------------
@dataclass
class Appointment:
    patient_id: str
    doctor_id: str
    date: str
    time_slot: str
    reason: str
    status: str = "Booked"  
    appointment_id: str = field(init=False)

    appointment_count:int = 0 

    def __post_init__(self):
        self.appointment_id = Appointment.generate_id()


    @classmethod
    def generate_id(cls) -> str:
        cls.appointment_count += 1
        return f"A{cls.appointment_count:}" 

    def display_appointment(self) -> None:
        print(

            f"[{self.appointment_id}] Patient ID: {self.patient_id}, Doctor ID: {self.doctor_id} |"
            f"{self.date}, Time Slot: {self.time_slot}, Reason: {self.reason}, Status: {self.status}"
        )   
    

#*---------Hospital System --------------

class HospitalSystem:
    def __init__(self):
        self.doctors: Dict[str, Doctor] = {}
        self.patients: Dict[str, Patient] = {}
        self.appointments: Dict[str, Appointment] = {}


    def add_doctor(self, doctor: Doctor) -> None:
        if doctor.Person_id in self.doctors:
            print("Doctor with this ID already exists.")
            return
        self.doctors[doctor.Person_id] = doctor
        print("Doctor added successfully.")


    def add_patient(self, patient: Patient) -> None:
        if patient.Person_id in self.patients:
            print("Patient with this ID already exists.")
            return
        self.patients[patient.Person_id] = patient
        print("Patient added successfully.")

    
    def book_appointment(self, patient_id: str,
                          doctor_id: str, 
                          date: str, 
                          time_slot: str, 
                          reason: str) -> None:
        patient = self.patients.get(patient_id)
        if not patient:
            print("Patient not found.")
            return
        
        doctor = self.doctors.get(doctor_id)
        if not doctor:
            print("Doctor not found.")
            return
        
        if not Doctor.is_valid_slot(time_slot):
            print("Invalid time slot format. Use HH:MM format.")
            return
        
        if not doctor.book_slot(time_slot):
            print("Time slot not available.")
            return
        
        appointment = Appointment(patient_id, doctor_id, date.strip(), time_slot.strip(), reason.strip())
        self.appointments[appointment.appointment_id] = appointment
        patient.appointments.append(appointment.appointment_id)

        print(f"Appointment booked successfully with ID: {appointment.appointment_id}")

    def cancel_appointment(self, appointment_id: str) -> None:
        appointment = self.appointments.get(appointment_id)

        if not appointment:
            print("Appointment not found.")
            return
        
        if appointment.status == "Cancelled":
            print("Appointment is already cancelled.")
            return
        
        appointment.status = "Cancelled"

        doctor = self.doctors.get(appointment.doctor_id)
        if doctor:
            doctor.add_slot(appointment.time_slot)  
        
        print(f"Appointment cancelled successfully.")




    def show_doctor_schedule(self, doctor_id: str) -> None:
        doctor = self.doctors.get(doctor_id)
        if not doctor:
            print("Doctor not found.")
            return
        print("\nDoctor details:")
        doctor.display_doctor()

     
    def show_patient_history(self, patient_id: str) -> None:
        patient = self.patients.get(patient_id)

        if not patient:
            print("Patient not found.")
            return
        print("\nPatient details:")
        patient.display_patient()

        print("\nMedical History:")
        history = patient.get_history()

        if not history:
            print("No medical history found.")
        else:
            for record in history:
                print(f"Date: {record['date']}, Issue: {record['issue']}") 


        print("\nAppointments:")
        if not patient.appointments:
            print("No appointments found.")
        else:
            for appointment_id in patient.appointments:
                appointment = self.appointments.get(appointment_id)
                if appointment:
                    appointment.display_appointment()
                


    def list_appointments(self) -> None:
        if not self.appointments:
            print("No appointments found.")
            return
        
        print("\nAll Appointments:")
        for appointment in self.appointments.values():
            appointment.display_appointment()






#*---------Helper Function --------------
def read_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Enter a valid number.") 


#*---------Main Function --------------             

hs = HospitalSystem()





while True:
    print("\n--- Hospital Management system ---")
    print("1. Add Doctor")
    print("2. Add patient")
    print("3. Book Appoinment")
    print("4. Cancel Appoinment")
    print("5. Show Doctor Slots/Schedule")
    print("6. Show Patient History")
    print("7. List All Appoinments")
    print("8. Exit")

    choice =read_int("Enter Choice")

    match choice:
        case 1:
            doctor_id = input("Enter Doctor ID: ").strip()
            name = input("Enter Name: ").strip()
            age = read_int("Enter Age: ")
            phone = input("Enter Phone: ").strip()
            specialization = input("Enter Specialization: ").strip()
            doctor = Doctor(doctor_id, name, age, phone, specialization)
            
            print("Add available slots for the doctor (type 'done' to stop):")
            while True:
                slot = input("Enter slot (HH:MM): ").strip()
                if slot.lower() == 'done':break
                doctor.add_slot(slot)
            
            hs.add_doctor(doctor)


        case 2:
            patient_id = input("Enter Patient ID: ").strip()
            name = input("Enter Name: ").strip()
            age = read_int("Enter Age: ")
            phone = input("Enter Phone: ").strip()
            patient = Patient(patient_id, name, age, phone)
            add = input("Add medical history now? (y/n): ").strip().lower()
            if add == 'y':
                date = input("Enter date (YYYY-MM-DD): ").strip()
                issue = input("Enter issue: ").strip()
                patient.add_medical_history({"date": date, "issue": issue})
                
            hs.add_patient(patient)

        case 3:
            patient_id = input("Enter Patient ID: ").strip()
            doctor_id = input("Enter Doctor ID: ").strip()
            
            if patient_id not in hs.patients:
                print("Patient not found.")
                continue

            if doctor_id not in hs.doctors:
                print("Doctor not found.")
                continue

            date = input("Enter date (YYYY-MM-DD): ").strip()

            doctor = hs.doctors[doctor_id]
            print("Available timeslots for the doctor:", doctor.get_slots())

            time_slot = input("Choose a timeslot (HH:MM): ").strip()
            reason = input("Reason: ").strip()

            hs.book_appointment(patient_id, doctor_id, date, time_slot, reason)


        case 4:
            appointment_id = input("Enter Appointment ID to cancel: ").strip()
            hs.cancel_appointment(appointment_id)

        case 5:
            doctor_id = input("Enter Doctor ID to view schedule: ").strip()
            hs.show_doctor_schedule(doctor_id)

        case 6:
            patient_id = input("Enter Patient ID to view history: ").strip()
            hs.show_patient_history(patient_id)

        case 7: 
            hs.list_appointments()
        case 8: print("Exiting"); break
        case _: print("Invalid choice. Please try again.")


        

