def stringsToJSON(keys, values):
    s = "{"
    for i in range(len(keys)):
        s = s + "\"" + keys[i] + "\": \"" + values[i] + "\""
        if (i < len(keys) - 1):
            s = s + ","
    s = s + "}"
    return s