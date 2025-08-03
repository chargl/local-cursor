from pathlib import Path


CREATE_FILE_TOOL = {
	"type": "function",
	"function": {
		"name": "create_file",
		"description": "Create a file in the project",
		"parameters": {
			"type": "object",
			"properties": {
				"file_name": {
					"type": "string",
					"description": "The relative path of the file to create (including its name), starting with './'"
				},
				"file_content": {
					"type": "string",
					"description": "The contents of the file to create"
				}
			},
			"required": [
				"file_name",
				"file_content"
			],
			"additionalProperties": False
		},
		"strict": True
	}
}

BASE_DIR = Path('project')


def create_file(file_name, file_content):
	file_path = Path(file_name)
	file_path = BASE_DIR / file_path

	print(file_path)

	with open(file_path, 'wb') as file:
		file.write(file_content.encode('utf-8'))

	return str(file_path)
