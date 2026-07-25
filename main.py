from flask import Flask, render_template, request, redirect, url_for, send_file
import pandas as pd
from datetime import datetime
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'temp'

inventory_data = None

# Ruta de la página principal
@app.route('/', methods=['GET', 'POST'])
def index():
    global inventory_data
    if request.method == 'POST':
        # Procesar el archivo CSV cargado por el usuario
        file = request.files['file']
        if file.filename == '':
            return redirect(request.url)
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        inventory_data = pd.read_csv(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        # Mostrar solo las primeras 10 filas por defecto
        per_page = 10
        page = 1
        start_idx = (page - 1) * per_page
        end_idx = start_idx + per_page
        paginated_data = inventory_data.iloc[start_idx:end_idx]
        return render_template('index.html', data=paginated_data.to_html(index=False), page=page)
    return render_template('index.html')



@app.route('/search', methods=['POST'])
def search():
    global inventory_data
    if request.method == 'POST':
        sku_list = request.form['sku_list']
        sku_list = sku_list.split(',')
        # Filtrar el DataFrame original con los SKU proporcionados
        filtered_data = inventory_data[inventory_data['SKU'].isin(sku_list)]
        return render_template('search.html', data=filtered_data.to_html(index=False))
    return render_template('search.html')

if __name__ == "__main__":
    app.run(debug=True)
