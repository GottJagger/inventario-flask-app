from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/', methods=['POST'])
def generar_lista_sku():
    skus = request.form.getlist('sku')
    print("Lista de SKU generada:", skus)
    # Aquí podrías hacer algo con la lista de SKU, como guardarla en una base de datos o procesarla de alguna manera.
    return render_template('index.html')
    
if __name__ == '__main__':
    app.run(debug=True)
