from pathlib import Path
from os import walk, path


LIST_FILES_TOOL = {
	"type": "function",
	"function": {
		"name": "list_files",
		"description": "Recursively lists all the files in a directory",
		"parameters": {
			"type": "object",
			"properties": {
				"pth": {
					"type": "string",
					"description": "The relative path of the folder to list content of. Project root is located at './project', so argument should always start with './project'. You likely should not need to use '..'"
				}
			},
			"required": [
				"pth",
			],
			"additionalProperties": False
		},
		"strict": True
	}
}

BASE_DIR = Path('.')


def list_files(pth):
	"""

	"""
	results = []
	# Sanitize the input
	if path.isabs(pth):
		return {'error': f'"{pth}" is an absolute path'}

	path_ = Path(pth)
	if not path_.exists():
		return {'error': f'"{pth}" does not exist'}

	if not BASE_DIR.resolve() in path_.resolve().parents:
		return {'error': f'"{pth}" is not within authorized paths'}

	if path_.is_dir():
		f = []
		d = []
		for root, dirs, files in walk(path_):
			for dir in dirs:
				d.append(path.join(root, dir))
			for file in files:
				f.append(path.join(root, file))
		results.append({
			'root': pth,
			'dirs': d,
			'files': f,
		})

	else:
		results.append({
			'root': pth,
			'dirs': [],
			'files': [pth]
		})

	return results
