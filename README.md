# Items CRUD API (Django REST Framework)

A simple CRUD (Create, Read, Update, Delete) API built with **Django** and **Django REST Framework**.  
This project includes basic endpoints for managing Items using serializers, models, and DRF views.

---

## 🚀 Features

- Fetch all items
- Create a new item
- JSON-based API using Django REST Framework
- ModelSerializer for easy data validation
- SQLite database (default)

---

## 📂 Project Structure

project/
│── base/
│ ├── models.py
│ ├── serializers.py
│ ├── views.py
│ └── urls.py
│
│── project_name/
│ ├── settings.py
│ ├── urls.py
│ └── wsgi.py
│
└── manage.py

yaml


---

## 🛠️ Setup Instructions

### 1️⃣ Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/items-crud-api.git
cd items-crud-api
2️⃣ Create a virtual environment
bash

python -m venv venv
3️⃣ Activate virtual environment
Windows

bash

venv\Scripts\activate
Mac/Linux

bash

source venv/bin/activate
4️⃣ Install dependencies
bash

pip install -r requirements.txt
🗄️ Apply Migrations
bash

python manage.py makemigrations
python manage.py migrate
▶️ Run the Server
bash

python manage.py runserver
The API will be available at:

cpp

http://127.0.0.1:8000/
📌 API Endpoints
✅ GET all items
bash

GET /api/items/
✅ Create an item
bash

POST /api/items/
Request Body Example

json

{
  "name": "Phone",
  "age": 2,
  "description": "Brand new item"
}
🧩 Example Views
python

@api_view(['GET'])
def getData(request):
    items = Item.objects.all()
    serializer = ItemSerializer(items, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def addItem(request):
    serializer = ItemSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data)
📜 License
This project is open-source and free to use for learning or development.

⭐ Contribute
Feel free to fork the repo and submit a pull request!
