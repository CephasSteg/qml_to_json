from qml_json_convertor import qml_to_json


if __name__ == "__main__":
    with open("K:\_Original_Codes\__benutzer\sma\mwi\charts\house_number_label.qml", "r") as f:
        qml_data = f.read()

    json_output = qml_to_json(qml_data)
    with open("house_number.json", "w") as f:
        f.write(json_output)
    print("Converted QML to JSON and saved as output.json")
