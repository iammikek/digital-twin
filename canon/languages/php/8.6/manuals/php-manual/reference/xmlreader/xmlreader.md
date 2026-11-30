<!-- Source: PHP Documentation, php/doc-en, reference/xmlreader/xmlreader.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The XMLReader extension is an XML Pull parser. The reader acts as a cursor going forward on the document stream and stopping at each node on the way.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

XMLReader

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::NONE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::ELEMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::ATTRIBUTE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::TEXT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::CDATA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::ENTITY_REF

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::ENTITY

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::PI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::COMMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::DOC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::DOC_TYPE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::DOC_FRAGMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::NOTATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::WHITESPACE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::SIGNIFICANT_WHITESPACE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::END_ELEMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::END_ENTITY

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::XML_DECLARATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::LOADDTD

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::DEFAULTATTRS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::VALIDATE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

XMLReader::SUBST_ENTITIES

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

attributeCount

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

baseURI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

depth

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

hasAttributes

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

hasValue

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

isDefault

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

isEmptyElement

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

localName

</div>

<div data-wrapper="1" role="class">

public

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

string

</div>

<div data-wrapper="1" role="class">

namespaceURI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

nodeType

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

prefix

</div>

<div data-wrapper="1" role="class">

public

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

string

</div>

<div data-wrapper="1" role="class">

xmlLang

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`attributeCount`  
The number of attributes on the node

`baseURI`  
The base URI of the node

`depth`  
Depth of the node in the tree, starting at 0

`hasAttributes`  
Indicates if node has attributes

`hasValue`  
Indicates if node has a text value

`isDefault`  
Indicates if attribute is defaulted from DTD

`isEmptyElement`  
Indicates if node is an empty element tag

`localName`  
The local name of the node

`name`  
The qualified name of the node

`namespaceURI`  
The URI of the namespace associated with the node

`nodeType`  
The node type for the node

`prefix`  
The prefix of the namespace associated with the node

`value`  
The text value of the node

`xmlLang`  
The xml:lang scope which the node resides

</div>

# Predefined Constants

## XMLReader Node Types

<div data-wrapper="1" role="class">

`XMLReader::NONE`  
No node type

`XMLReader::ELEMENT`  
Start element

`XMLReader::ATTRIBUTE`  
Attribute node

`XMLReader::TEXT`  
Text node

`XMLReader::CDATA`  
CDATA node

`XMLReader::ENTITY_REF`  
Entity Reference node

`XMLReader::ENTITY`  
Entity Declaration node

`XMLReader::PI`  
Processing Instruction node

`XMLReader::COMMENT`  
Comment node

`XMLReader::DOC`  
Document node

`XMLReader::DOC_TYPE`  
Document Type node

`XMLReader::DOC_FRAGMENT`  
Document Fragment node

`XMLReader::NOTATION`  
Notation node

`XMLReader::WHITESPACE`  
Whitespace node

`XMLReader::SIGNIFICANT_WHITESPACE`  
Significant Whitespace node

`XMLReader::END_ELEMENT`  
End Element

`XMLReader::END_ENTITY`  
End Entity

`XMLReader::XML_DECLARATION`  
XML Declaration node

</div>

## XMLReader Parser Options

<div data-wrapper="1" role="class">

`XMLReader::LOADDTD`  
Load DTD but do not validate

`XMLReader::DEFAULTATTRS`  
Load DTD and default attributes but do not validate

`XMLReader::VALIDATE`  
Load DTD and validate while parsing

`XMLReader::SUBST_ENTITIES`  
Substitute entities and expand references

</div>

# Changelog

| Version | Description                        |
|---------|------------------------------------|
| 8.4.0   | The class constants are now typed. |
