strict = 0 # check if the word is possible to make with the limited tiles in real Scrabble
game = 1 # 0 for scrabble; 1 for super scrabble

letteramounts = {
	"a": [9, 16][game],
	"b": [2, 4][game],
	"c": [2, 6][game],
	"d": [4, 8][game],
	"e": [12, 24][game],
	"f": [2, 4][game],
	"g": [3, 5][game],
	"h": [2, 5][game],
	"i": [9, 13][game],
	"j": [1, 2][game],
	"k": [1, 2][game],
	"l": [4, 7][game],
	"m": [2, 6][game],
	"n": [6, 13][game],
	"o": [8, 15][game],
	"p": [2, 4][game],
	"q": [1, 2][game],
	"r": [6, 13][game],
	"s": [4, 10][game],
	"t": [6, 15][game],
	"u": [4, 7][game],
	"v": [2, 3][game],
	"w": [2, 4][game],
	"x": [1, 2][game],
	"y": [2, 4][game],
	"z": [1, 2][game],
	"?": [2, 4][game] # haven't added functionality for this yet
}

with open("dictionary.txt") as file:
  wordlist = file.readlines()
file.close()
wordlist = [wordlist[i].strip().lower() for i in range(len(wordlist))]
wordlist.remove("a")
wordlist.remove("i")
wordlist.remove("o")

while True:
	scorelist = {}
	letters = []
	print(end = "\033c")
	while letters == []:
		letters = list(input("Enter the letters you have with no spaces between them\nExample:rstlne\n").lower())
		if strict:
			for letter in letteramounts:
				if letters.count(letter) > letteramounts[letter]:
					print(f"In {["Scrabble", "Super Scrabble"][game]} there are only {letteramounts[letter]} {letter.upper()}s")
					letters = []
	letters.sort()
	print("\nWith those letters you can spell")
	for i in range(len(wordlist)):
		word = True
		temp = letters.copy()
		for j in range(len(wordlist[i])):
			if not wordlist[i][j] in temp:
				word = False
				break
			else:
				temp.remove(wordlist[i][j])
		if word:
			score = 0
			for j in range(len(wordlist[i])):
				if wordlist[i][j] in "qz":
					score += 10
				elif wordlist[i][j] in "jx":
					score += 8
				elif wordlist[i][j] == "k":
					score += 5
				elif wordlist[i][j] in "fhvwy":
					score += 4
				elif wordlist[i][j] in "bcmp":
					score += 3
				elif wordlist[i][j] in "dg":
					score += 2
				elif wordlist[i][j] in "aeilnorstu":
					score += 1
			scorelist[wordlist[i]] = score
	temp = []
	for word in scorelist:
		temp.append(scorelist[word])
	if temp != []:
		for i in range(max(temp), 0, -1):
			for word in scorelist:
				if scorelist[word] == i:
					print(f"{word.capitalize()}{" " * (16 - len(word))}{scorelist[word]} points")
	else:
		print("nothing...")
	input("\nPress enter to enter another set of letters")