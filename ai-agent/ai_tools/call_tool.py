from create_file import create_file
from list_files import list_files
from read_file import read_file

from libs.logger import getLogger

LOGGER = getLogger('call_tools')


def call_tool(tool_call):
	"""

	"""
	LOGGER.info(f'Function call: {tool_call}, args: {tool_call.function.parsed_arguments}')

	if tool_call.type == 'function':
		if tool_call.function.name == 'create_file':
			return create_file(**tool_call.function.parsed_arguments)

		if tool_call['function']['name'] == 'list_files':
			return list_files(**tool_call.function.parsed_arguments)

		if tool_call['function']['name'] == 'read_file':
			return read_file(**tool_call.function.parsed_arguments)
