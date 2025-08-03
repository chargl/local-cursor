from libs import SETTINGS
from openai import OpenAI
from ai_tools import call_tool, CREATE_FILE_TOOL, READ_FILE_TOOL, LIST_FILES_TOOL

from json import dumps

from pprint import pprint

client = OpenAI()
client.base_url = SETTINGS.openai_api_base
client.api_key = SETTINGS.openai_api_key

messages = [
    {'role': 'system', 'content': '''
You are a helpful code assistant.
The user is going to ask you help for his developer tasks within a python project.
To help the user, you may use tools at your disposal
    '''}
]


messages.append({'role': 'user', 'content': 'Write me a Hello World program in python. Give the file an exotic name'})
completion = client.chat.completions.parse(
    model='qwen3:8b',
    messages=messages,
    tools=[CREATE_FILE_TOOL]
)
response = completion.choices[0].message
messages.append({'role': response.role, 'content': response.content})
pprint(response)

print('-------------------------')
if response.tool_calls:
    for call in response.tool_calls:
        result = call_tool(call)
        messages.append({
            'role': 'tool',
            'tool_call_id': call.id,
            'content': dumps(result) if result else ''
        })
    messages.append(
        {
            'role': 'system',
            'content': 'You have been provided the result of the function call. If it\'s not empty, it returned the path of the created file. You can explain the actions done'
        }
    )
print('-------------------------')
completion = client.chat.completions.parse(
    model='qwen3:8b',
    messages=messages
)
response = completion.choices[0].message
pprint(response)
messages.append({'role': response.role, 'content': response.content})

print('-------------------------')
messages.append({'role': 'user', 'content': f'what files are in my project right now?'})
completion = client.chat.completions.parse(
    model='qwen3:8b',
    messages=messages,
    tools=[LIST_FILES_TOOL]
)
response = completion.choices[0].message
pprint(response)

print('-------------------------')
messages.append({'role': response.role, 'content': response.content})
if response.tool_calls:
    for call in response.tool_calls:
        result = call_tool(call)
        messages.append({
            'role': 'tool',
            'tool_call_id': call.id,
            'content': dumps(result) if result else ''
        })
    messages.append({'role': 'system', 'content': 'You have been provided the result of the function call. Now you can answer the user\'s question'})

print('-------------------------')
completion = client.chat.completions.parse(
    model='qwen3:8b',
    messages=messages,
)
response = completion.choices[0].message
messages.append({'role': response.role, 'content': response.content})
pprint(response)

print('-------------------------')
messages.append({'role': 'user', 'content': '''Did you see any unexpected files in hte project? I thought it was empty, so if there's more files than the file we just created, i need to know what they are and what they do. You should be able to read their content'''})
completion = client.chat.completions.parse(
    model='qwen3:8b',
    messages=messages,
    tools=[READ_FILE_TOOL]
)
response = completion.choices[0].message
pprint(response)
if response.tool_calls:
    for call in response.tool_calls:
        result = call_tool(call)
        messages.append({
            'role': 'tool',
            'tool_call_id': call.id,
            'content': dumps(result) if result else ''
        })
    messages.append({'role': 'system', 'content': 'You have been provided the result of the function call. Now you can answer the user\'s question'})

print('-------------------------')
completion = client.chat.completions.parse(
    model='qwen3:8b',
    messages=messages,
)
response = completion.choices[0].message
pprint(response)
messages.append({'role': response.role, 'content': response.content})

print('-------------------------')
# messages.append({'role': 'user', 'content': 'Please analyze the files you\'re not sure of. You should be able to read their content'})
# completion = client.chat.completions.parse(
#     model='qwen3:8b',
#     messages=messages,
#     tools=[READ_FILE_TOOL]
# )
# response = completion.choices[0].message
# pprint(response)
# if response.tool_calls:
#     for call in response.tool_calls:
#         result = call_tool(call)
#         messages.append({
#             'role': 'tool',
#             'tool_call_id': call.id,
#             'content': dumps(result) if result else ''
#         })
#     messages.append({'role': 'system', 'content': 'You have been provided the result of the function call. Now you can answer the user\'s question'})
#
# print('-------------------------')
# completion = client.chat.completions.parse(
#     model='qwen3:8b',
#     messages=messages,
# )
# response = completion.choices[0].message
# pprint(response)
messages.append({'role': response.role, 'content': response.content})

pprint(messages)