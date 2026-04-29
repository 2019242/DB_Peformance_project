Dockerized Σύγκριση Απόδοσης PostgreSQL vs MongoDB

Αυτό το έργο συγκρίνει την απόδοση των PostgreSQL και MongoDB χρησιμοποιώντας ένα περιβάλλον βασισμένο σε Docker και ένα σύνολο δεδομένων 50.000 εγγραφών φοιτητών.

1. Απαιτήσεις Έργου

Πριν εκτελέσετε το έργο, βεβαιωθείτε ότι έχετε εγκαταστήσει:

```
Λογισμικό
Python 3.9+
Docker Desktop
pip (διαχειριστής πακέτων Python)

Εξαρτήσεις Python
```

Εγκαταστήστε τις απαιτούμενες βιβλιοθήκες:

```
    pip install -r requirements.txt

```

2. Εκκίνηση Docker Containers

Βεβαιωθείτε ότι το Docker εκτελείται και στη συνέχεια ξεκινήστε τις βάσεις δεδομένων:

    docker compose up -d

Αυτό θα εκκινήσει:

PostgreSQL container
MongoDB container

Ελέγξτε τα ενεργά containers:

    docker ps


3. Δημιουργία Συνόλου Δεδομένων

Δημιουργήστε το σύνολο δεδομένων (50.000 εγγραφές φοιτητών):

```
    python scripts/generate_dataset.py

```

Αυτό δημιουργεί:

```

    data/student_dataset.csv

```

4. Ρύθμιση Βάσης Δεδομένων

Δημιουργία Πίνακα PostgreSQL

Ο πίνακας δημιουργείται αυτόματα χρησιμοποιώντας:

```

    postgres/init.sql

```

Αυτό εκτελείται όταν το Docker ξεκινά την PostgreSQL.

5. Εισαγωγή Δεδομένων στις Βάσεις

Εισαγωγή στην PostgreSQL
python scripts/insert_postgres.py

Εισαγωγή στη MongoDB
python scripts/insert_mongo.py

6. Εκτέλεση Benchmark Απόδοσης

Εκτελέστε το script σύγκρισης:

    python scripts/benchmark.py

Αυτό θα:

Εκτελέσει δοκιμές SELECT, UPDATE και AGGREGATION
Εμφανίσει χρόνους εκτέλεσης
Δημιουργήσει γραφήματα απόδοσης
