student = {
    "name": "Nguyễn Xuân Nhất",
    "scores": {
        "math": 9,
        "english": 8,
        "history": 7
    }
}

englishPoint = student["scores"]["english"]
mathPoint = student["scores"]["math"]
historyPoint = student["scores"]["history"]
print("Điểm tiếng anh: ", englishPoint)
print("Điểm trung bình: ", (englishPoint + mathPoint + historyPoint)/3)

