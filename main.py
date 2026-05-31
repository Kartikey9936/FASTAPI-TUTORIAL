from fastapi import FastAPI ,Path,HTTPException,Query
import json
app = FastAPI()


def load_data():
    with open('data.json', 'r') as f:
        data = json.load(f)
    return data


@app.get("/")
def hello():
    return {'message': 'Patient APP'}

@app.get("/about")
def about():
    return {'message': 'YOU can access patient information here' }

@app.get("/view")
def view():
    data = load_data()
    return data

@app.get("/patient/{patient_id}") #passing patient_id in function 
def view_patient(patient_id : str  = Path(..., description = 'patientt ID in DB',example = 'P001')):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    # return {'message': 'YOUR data not found' }
    raise HTTPException(status_code = 404, detail = "Patient not found")

@app.get("/sort")
def sort_patient(sort_by : str = Query(..., description ='sort by height , weight, BMI ' ), order: str = Query('asc' , description = 'sort by asc or desc order')):
    valid_fields = ['height','weight','BMI']
    if sort_by not in valid_fields:
        raise HTTPException(status_code = 404, description = 'choose valid field')
    valid_order = ['asc','desc']
    if order not in valid_order:
        raise HTTPException(status_code = 404, description = 'choose valid order')
    
    data = load_data()
    sort_order = True if order == 'desc' else False
    sorted_data = sorted(data.values(), key = lambda x : x.get(sort_by,0), reverse = sort_order)
    return sorted_data


