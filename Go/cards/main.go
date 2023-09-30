package main

func main() {
	cards := newDeck()
	cards.print("cards:")
	cards.shuffle()
	cards.saveToFile("_card")
	newCards := newDeckFromFile("_card")
	newCards.print("Shuffled from file:")
	hand, remanding := deal(newCards, 5)
	hand.print("hand is:")
	remanding.print("remanding is:")
}
