
# Sign Bridge AI
# Gesture to Text Conversion

def convert_gesture(gesture):

    gesture_dictionary = {
        "OPEN HAND": "Open hand detected",
        "FIST": "Fist detected",
        "GESTURE NOT MAPPED": "Unknown gesture"
    }

    return gesture_dictionary.get(
        gesture,
        "Unknown gesture"
    )


if __name__ == "__main__":

    test_gestures = [
        "OPEN HAND",
        "FIST",
        "GESTURE NOT MAPPED"
    ]

    for gesture in test_gestures:
        text = convert_gesture(gesture)
        print("Gesture:", gesture)
        print("Text:", text)
        print("----------------")
      
