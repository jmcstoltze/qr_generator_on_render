# Generador de Códigos QR

Una aplicación web simple construida con Django que permite generar códigos QR para cualquier URL. No requiere base de datos y se puede desplegar fácilmente en Render.

🔗 Demo: https://qr-generator-on-render.onrender.com

## 🚀 Características

- ✅ Genera códigos QR para cualquier URL
- ✅ Personalizable: tamaño, borde, color y fondo
- ✅ Descarga directa del código QR en formato PNG
- ✅ Interfaz responsive con Bootstrap
- ✅ Sin necesidad de base de datos
- ✅ Despliegue gratuito en Render

## 📋 Requisitos Previos

- Python 3.8+
- pip (gestor de paquetes de Python)
- Git

## 🛠️ Instalación y Ejecución Local

### 1. Clonar el repositorio
```bash
git clone <url-del-repositorio>
cd qr_generator_on_render
```

### 2. Crear y activar entorno virtual
```bash
# Crear entorno virtual
python -m venv vdjango

# Activar entorno virtual
# Linux/Mac:
source vdjango/bin/activate

# Windows:
# vdjango\Scripts\activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar la aplicación
```bash
# Crear migraciones (aunque no usemos base de datos)
python manage.py migrate

# Recopilar archivos estáticos
python manage.py collectstatic
```

### 5. Ejecutar el servidor de desarrollo
```bash
python manage.py runserver
```

### 6. Acceder a la aplicación
```bash
http://localhost:8000
```