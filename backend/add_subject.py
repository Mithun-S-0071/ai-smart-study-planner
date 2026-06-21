from app.firebase.firebase_config import db

daa_data = {
    "subjectName": "Your Subject Name",

    "units":
        {
            "unitName": "UNIT XX - XXXXX",
            "topics": [
                "List of topics",
            ]
        },


    "practicals": [
        "List of practicals"
    ],

    "textBooks": [
        "Textbook References",
    ],

    "referenceBooks": [
        "Reference Book References",
    ]
}

# Create/update Firestore document
db.collection("subjects").document("daa").set(daa_data)

print("Subject added successfully!")