from fastapi import FastAPI, File, UploadFile
import pandas as pd 
import io

app = FastAPI()

@app.get("/")

def home():
    return{'message':'ETL API is Running🏃‍♂️'}

@app.post("/clean_csv/")
async def clean_csv(file: UploadFile = File(...)):

    # ===> ETL CODE STARTS ===>

    # READING CSV FILE HERE
    df = pd.read_csv(file.file)

    # CLEANING CSV 
    clean_df = df

    # Normalizing the column names
    clean_df.columns = clean_df.columns.str.strip().str.lower()

    # Droping duplicates
    clean_df = clean_df.drop_duplicates()

    #Standarizing the Text columns 
    clean_df['name'] = clean_df['name'].str.title()
    clean_df['country'] = clean_df['country'].str.upper()

    #Cleaning Email Addresses
    clean_df = clean_df[clean_df['email'].notnull()]
    clean_df = clean_df[clean_df['email'].str.contains('@',na = False)]
    clean_df = clean_df[clean_df['email'].str.contains('.com', na = False)]

    # Handling Missing Values
    clean_df['age'] = pd.to_numeric(clean_df['age'], errors= 'coerce')
    clean_df['age'] = clean_df['age'].fillna(clean_df['age'].median())
    clean_df['gender'] = clean_df['gender'].fillna('Unknown')
    clean_df['name'] = clean_df['name'].fillna('Unknown') 

    # Normalizing Gender Values*
    clean_df['gender'] = clean_df['gender'].str.lower()

    clean_df['gender'] = clean_df['gender'].replace({
        'm':'Male', 'male':'Male',
        'f': 'Female', 'female':'Female',
        'unknown': 'Unkonwn', ' ': 'Unknown'
    })

    # Standardizing SignUp Date Format
    clean_df['signup_date'] = pd.to_datetime(clean_df['signup_date'],errors = 'coerce')
    clean_df = clean_df[clean_df['signup_date'].notnull()]

    # ===> ETL CODE ENDS ===>

    output = io.StringIO()
    clean_df.to_csv(output, index=False)
    output.seek(0)

    return{"clean_csv": output.getvalue()}
   