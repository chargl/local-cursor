from pathlib import Path
from os import path


READ_FILE_TOOL = {
	"type": "function",
	"function": {
		"name": "read_file",
		"description": "Read file's content",
		"parameters": {
			"type": "object",
			"properties": {
				"filepath": {
					"type": "string",
					"description": "The path of the file you want to read. Project root is located at './project' so you should always start with this, and you should never have to use .."
				}
			},
			"required": [
				"filepath",
			],
			"additionalProperties": False
		},
		"strict": True
	}
}

BASE_DIR = Path('.')


def read_file(filepath):
	"""

	"""
	# Sanitize the input
	if path.isabs(filepath):
		return {'error': f'"{filepath}" is an absolute path'}

	path_ = Path(filepath)
	if not path_.exists():
		return {'error': f'"{filepath}" does not exist'}

	if not BASE_DIR.resolve() in path_.resolve().parents:
		return {'error': f'"{filepath}" is not within authorized paths'}

	if not path_.is_file():
		return {'error': f'"{filepath}" is not a file'}

	with open(path_, 'r') as file:
		lines = file.read()

	return {
		'filepath': filepath,
		'content': lines
	}
