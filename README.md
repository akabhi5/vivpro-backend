# Vivpro backend

Loads all the songs when we start the server and stores in memory.

## Steps to start server

### 1. Create a Virtual Environment and Activate

```bash
python -m venv venv
.\venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Server


```bash
python app.py
```

---

## API Endpoints

### Health Check

**`GET /`**

* Returns a message

---

### Songs

**`GET /songs`**

* Returns a list of all the songs with pagination

```
curl --location 'http://localhost:5000/songs'
```

```
curl --location 'http://localhost:5000/songs?page=2&per_page=5'
```


**`GET /songs/title/<string:title>`**

* Searches the based on title

```
curl --location 'http://localhost:5000/songs/title/About The Distance'
```

**`POST /songs/<song_id>/rating`**

* Sets the rating of the song out of 5.

```
curl --location 'http://localhost:5000/songs/60ONwBU0GgM3kJhPEOhTx0/rating' \
--header 'Content-Type: application/json' \
--data '{
  "rating": 6
}'
```

---

> By default the server runs at **[http://localhost:5000/](http://localhost:5000/)**
