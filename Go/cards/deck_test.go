package main

import (
	"os"
	"testing"
)

func TestNewDeck(t *testing.T) {
	d := newDeck()
	l := len(d)
	if l != 16 {
		t.Errorf("Expected 16 cards but got %v", l)
	}

	if d[0] != "Ace of hearts" {
		t.Errorf("Expected Ace of hearts as first card but got %v", d[0])
	}

	{
		last := d[l-1]
		if last != "Three of spades" {
			t.Errorf("Expected Three of spades but got %v", last)
		}
	}
}

func TestSaveToFileAndNewDeckFromFile(t *testing.T) {
	os.Remove("_deckTesting")
	{
		d := newDeck()
		err := d.saveToFile("_deckTesting")
		if err != nil {
			t.Errorf("Expected Three of spades but got %v", err)
		}
	}
	{
		l := len(newDeckFromFile("_deckTesting"))
		if l != 16 {
			t.Errorf("Expected 16 cards but got %v", l)
		}
	}
	os.Remove("_deckTesting")
}
