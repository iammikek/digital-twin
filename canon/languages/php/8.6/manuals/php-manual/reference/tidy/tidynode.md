<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidynode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

An HTML node in an HTML file, as detected by tidy.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

tidyNode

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

value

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

name

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

type

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

line

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

column

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

proprietary

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

id

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

array

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

attribute

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

array

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

child

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`value`  
The HTML representation of the node, including the surrounding tags.

`name`  
The name of the HTML node

`type`  
The type of the node (one of the [nodetype constants](#tidy.constants.nodetype), e.g. `TIDY_NODETYPE_PHP`)

`line`  
The line number at which the tags is located in the file

`column`  
The column number at which the tags is located in the file

`proprietary`  
Indicates if the node is a proprietary tag

`id`  
The ID of the node (one of the [tag constants](#tidy.constants.tag), e.g. `TIDY_TAG_FRAME`)

`attribute`  
An array of string, representing the attributes names (as keys) of the current node.

`child`  
An array of `tidyNode`, representing the children of the current node.

</div>
