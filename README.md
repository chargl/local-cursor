# local-cursor

Attempt at developping a local cursor alternative in python. 
Not because I would like to use it (let's be real, there's no way it hell it works as seamlessly as cursor, be it in local model use or overall system integration) but because I'm curious.

I will be using text-generation-webui to run my local model, mainly because it is a drop-it replacement to the OpenAPI API, meaning this project might not be completely useless if someone ever decided to use an actual model.

## Initialisation

I'm using my own local stack of text-generation-webui docker image as a drop-in submodule in github. To initialize the project, do 
```bash
git submodule init
```
