import sys
import os
import sys

API_SECRET = "super-secret-key-12345"
API_KEY = "another-secret-key"

def bad_function(data):
    password = "admin123"
    global x
    x = 5
    result = []
    for i in range(len(data)):
        result.append(data[i] * 2)
    if len(data) > 0:
        if data[0] > 0:
            if data[0] < 100:
                if data[0] != 50:
                    pass
    try:
        eval(data)
    except:
        pass
    with open("test.txt") as f:
        content = f.read()
    return result

class Service:
    def handle(self, request):
        # TODO: implement error handling
        # FIXME: this is insecure
        pass
