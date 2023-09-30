package main

import (
	"fmt"
	"path"
)

func (folder *directory) ProcessFolder(formats *[]string) {
	for _, f := range folder.content {
		name := f.Name()
		if f.IsDir() {
			dir := ReadDir(folder.path + `\` + name)
			dir.ProcessFolder(formats)
		} else {
			fmt.Println(path.Ext(name))
		}
	}
}
