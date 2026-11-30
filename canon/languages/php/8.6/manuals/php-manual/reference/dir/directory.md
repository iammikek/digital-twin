<!-- Source: PHP Documentation, php/doc-en, reference/dir/directory.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Instances of `Directory` are created by calling the `dir` function, not by the [new](#language.oop5.basic.new) operator.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

Directory

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

path

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

resource

</div>

<div data-wrapper="1" role="class">

handle

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`path`  
The directory that was opened.

`handle`  
Can be used with other directory functions such as `readdir`, `rewinddir` and `closedir`.

</div>

# Changelog

| Version | Description                                          |
|---------|------------------------------------------------------|
| 8.5.0   | The class is now final.                              |
| 8.1.0   | The `path` and `handle` properties are now readonly. |
