# Guide to make plugins:

Right now plugins are in beta, so it will be unstable and many things are unimplemented.

## ⚠️ THE DOCUMENTATION IS STILL IN THE WORKS SO IT DOESN'T COVER EVERYTHING ⚠️

## How to develop
Use the example plugin as a reference.

Risa is built in python 3.13 due to some issues with newer python versions.

So the main file can be configured using plugin.json in the "entry": "main.py".
You can configure the plugin via plugin.json.
# phrases.py
These are the phrases you use to activate the command.
```py 
nlp = True/False
```
This is basically to enable [Natural Language Processing](https://www.ibm.com/think/topics/natural-language-processing)
Enable if you want it to guess.
```py
phrases = []
```
This is the phrases. It is a list of strings so for example:
```py 
phrases = ["Hello World", "World", "Test"]
```

# main.py
```py
def run():
    # Your code here
```
This is your main function. Use this for your main code.

# ui.py
The UI, its basicaly just html

# Requirements.txt

You can add custom libaries for your plugin, but to use then you have to bundle them into the plugin.

Run bundle_libs.py (python 3.13) to do it easily.

Make sure that the libaries you want to bundle are in requirements.txt