<!-- Source: PHP Documentation, php/doc-en, reference/xml/book.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

XML (eXtensible Markup Language) is a data format for structured document interchange on the Web. It is a standard defined by The World Wide Web consortium (W3C). Information about XML and related technologies can be found at <https://www.w3.org/XML/>.

This PHP extension implements support for James Clark's expat in PHP. This toolkit lets you parse, but not validate, XML documents. It supports three source [character encodings](#xml.encoding) also provided by PHP: `US-ASCII`, `ISO-8859-1` and `UTF-8`. `UTF-16` is not supported.

This extension lets you [create XML parsers](#function.xml-parser-create) and then define *handlers* for different XML events. Each XML parser also has a few [parameters](#function.xml-parser-set-option) you can adjust.
