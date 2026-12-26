
from fastapi import FastAPI,Form

from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/",response_class=HTMLResponse)
def read_form():
    return """
    <html>
        <body>
            <h2>Fastapi Number adder</h2>
            <form action="/add" method="post">
             <input type="number" name="num1" placeholder="First Number" required>
             +
             <input type="number" name="num2" placeholder="Second Number" required>
             <button type="submit">ADD</button>
            </form>
        </body>
    </html>
    """
    
@app.post("/add",response_class=HTMLResponse)
def add_numbers(num1:int = Form(...),num2:int = Form(...)):
    result = num1 + num2
    return f"""
    <html>
        <body>
            <h2> Result :{num1} +{num2} = {result} </h2>
            <a href="/">Calculate again</a>
        </body>
    </html>
    """
