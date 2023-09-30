package main

import (
	"fmt"
	"math/rand"
	"os"
	"strings"
	"time"
)

type deck []string

func newDeck() deck {
	var d deck
	sets := [4]string{"hearts", "diamonds", "clubs", "spades"}
	values := [4]string{"Ace", "One", "Two", "Three"}
	for _, set := range sets {
		for _, value := range values {
			d = append(d, value+" of "+set)
		}
	}
	return d
}

func (d deck) print(message string) {
	fmt.Println(message)
	for i, card := range d {
		fmt.Println(i, card)
	}
}

func deal(d deck, handSize int8) (deck, deck) {
	return d[:handSize], d[handSize:]
}

func (d deck) toString() string {
	return strings.Join([]string(d), ",")
}

func (d deck) saveToFile(fileName string) error {
	return os.WriteFile(fileName, []byte(d.toString()), 0666)
}

func newDeckFromFile(fileName string) deck {
	d, err := os.ReadFile(fileName)
	if err != nil {
		os.Exit(1)
	}
	return deck(strings.Split(string(d), ","))
}

func (d deck) shuffle() {
	source := rand.NewSource(time.Now().UnixNano())
	r := rand.New(source)

	for i := range d {
		j := r.Intn(len(d))
		d[i], d[j] = d[j], d[i]
	}
}
