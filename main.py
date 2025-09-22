from pyscript import document, display 

def generate_message(e): #put e for event handling
    name = document.getElementById("name").value
    age = document.getElementById("age").value
    school = document.getElementById("school").value

    prof = f""" Student Profile:P 
    Name : {name}
    Age : {age}
    School : {school}

    Notes: {name} is currently {age} years old and studies at {school}. \n This information was gathered through input fields and displayed using a multiline string in Python via PyScript.
    """ #multiline string
    document.getElementById("message").innerText = prof #innerText so that the text from the HTML will show up