from pyweb import pydom

def checkgrade(event):
    grade_input = pydom["#grade"][0]
    result_display = pydom["#result"][0]
    
    try:
        percent = float(grade_input.value)
        
        if percent > 100 or percent < 0:
            status = "Enter a score between 0 and 100."
        elif percent >= 90 :
            status = f"Excellent, {percent}% is above passing."
        elif percent >= 75:
            status = f"Cool, {percent}% is just passing."
        else:
            status = f"Erm, {percent}% is failing."
            
        result_display.html = status
        
    except ValueError:
        result_display.html = "Please enter a valid value."
