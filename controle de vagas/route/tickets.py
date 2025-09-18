from flask import Blueprint, render_template
import random
ticket_route = Blueprint("ticket", __name__)
""""""""""
/ticket (get) gerar um ticket aleatorio
/ticket/upadate (post) armazenar um ticket no banco de dados 
/ticket/pagar (get) ticket que esta armazenado no ip
/ticket (delete) deletar o ticket do banco de dados
"""""""""
data_ticket = []
hora_tickets = random.randint(1,24)
tarifa = 5
porhora = tarifa * hora_tickets
contador = 1
@ticket_route.route('/')
def ticket():
    
    while contador == 1:
        i = random.randint(0, 100)
        data_ticket.append(i)
        break
    return render_template("lista_tickets.html", data_ticket = data_ticket)

@ticket_route.route('/', methods = ['POST'])
def ticket_post():
    pass

@ticket_route.route('/pay')
def ticket_new():
   
    return render_template("pay.html", data_ticket = data_ticket)

@ticket_route.route('/pay/methods')
def ticket_pay():
        hora_tickets
        return render_template("methods.html", data_ticket = data_ticket, hora_tickets = hora_tickets, porhora = porhora )



