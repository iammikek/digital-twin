<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents an entire HTML or XML document; serves as the root of the document tree.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

DOMDocument

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

DOMNode

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

DOMParentNode

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited constants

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

DOMDocumentType

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

doctype

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

DOMImplementation

</div>

<div data-wrapper="1" role="class">

implementation

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

DOMElement

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

documentElement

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

null

</div>

<div data-wrapper="1" role="class">

actualEncoding

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

encoding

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

null

</div>

<div data-wrapper="1" role="class">

xmlEncoding

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

standalone

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

xmlStandalone

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

version

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

xmlVersion

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

strictErrorChecking

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

documentURI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

mixed

</div>

<div data-wrapper="1" role="class">

config

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

formatOutput

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

validateOnParse

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

resolveExternals

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

preserveWhiteSpace

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

recover

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

substituteEntities

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

DOMElement

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

firstElementChild

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

DOMElement

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

lastElementChild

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

childElementCount

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited properties

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Properties

<div data-wrapper="1" role="class">

`actualEncoding`  
*Deprecated as of PHP 8.4.0*. Actual encoding of the document, is a readonly equivalent to `encoding`.

`childElementCount`  
The number of child elements.

`config`  
*Deprecated as of PHP 8.4.0*. Configuration used when `DOMDocument::normalizeDocument` is invoked.

`doctype`  
The Document Type Declaration associated with this document.

`documentElement`  
The `DOMElement` object that is the first document element. If not found, this evaluates to `null`.

`documentURI`  
The location of the document or `null` if undefined.

`encoding`  
Encoding of the document, as specified by the XML declaration. This attribute is not present in the final DOM Level 3 specification, but is the only way of manipulating XML document encoding in this implementation.

`firstElementChild`  
First child element or `null`.

`formatOutput`  
Nicely formats output with indentation and extra space. This has no effect if the document was loaded with `preserveWhitespace` enabled.

`implementation`  
The `DOMImplementation` object that handles this document.

`lastElementChild`  
Last child element or `null`.

`preserveWhiteSpace`  
Do not remove redundant white space. Default to `true`. Setting this to `false` has the same effect as passing `LIBXML_NOBLANKS` as `option` to DOMDocument::load etc.

`recover`  
*Proprietary*. Enables recovery mode, i.e. trying to parse non-well formed documents. This attribute is not part of the DOM specification and is specific to libxml.

`resolveExternals`  
Set it to `true` to load external entities from a doctype declaration. This is useful for including character entities in your XML document.

`standalone`  
*Deprecated*. Whether or not the document is standalone, as specified by the XML declaration, corresponds to `xmlStandalone`.

`strictErrorChecking`  
Throws `DOMException` on errors. Default to `true`.

`substituteEntities`  
*Proprietary*. Whether or not to substitute entities. This attribute is not part of the DOM specification and is specific to libxml. Default to `false`.

> [!CAUTION]
> Enabling entity substitution may facilitate XML External Entity (XXE) attacks.

`validateOnParse`  
Loads and validates against the DTD. Default to `false`.

> [!CAUTION]
> Enabling validating the DTD may facilitate XML External Entity (XXE) attacks.

`version`  
*Deprecated*. Version of XML, corresponds to `xmlVersion`.

`xmlEncoding`  
An attribute specifying, as part of the XML declaration, the encoding of this document. This is `null` when unspecified or when it is not known, such as when the Document was created in memory.

`xmlStandalone`  
An attribute specifying, as part of the XML declaration, whether this document is standalone. This is `false` when unspecified. A standalone document is one where there are no external markup declarations. An example of such a markup declaration is when the DTD declares an attribute with a default value.

`xmlVersion`  
An attribute specifying, as part of the XML declaration, the version number of this document. If there is no declaration and if this document supports the "XML" feature, the value is "1.0".

</div>

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | `actualEncoding` and `config` are formally deprecated now. |
| 8.0.0 | `DOMDocument` implements DOMParentNode now. |
| 8.0.0 | The unimplemented method DOMDocument::renameNode has been removed. |

# Notes

# See Also

<div data-wrapper="1" role="class">

[W3C specification for Document](https://www.w3.org/TR/2003/WD-DOM-Level-3-Core-20030226/DOM3-Core.html#core-i-Document)

</div>
