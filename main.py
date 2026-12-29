"""Print the day record/log text."""
import pathlib
print(pathlib.Path(__file__).with_name("the_record.txt").read_text(), end="")
