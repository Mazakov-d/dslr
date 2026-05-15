#!/usr/bin/env python3
import sys

def main():
	if len(sys.argv) < 2:
		exit("Error: Usage: ./describe.py [filename]")
	try:
		with open(sys.argv[1], "r") as file:
			lines = file.readlines()
			for line in lines[1::]:
				features = line.split(",")
				for feature in features[1::]:
					try:
						float(feature)
						print(feature)
					except Exception:
						print("Not a number don't matter.")
	except Exception:
		exit("No such file or directory."	)

if __name__ == "__main__":
	main()
