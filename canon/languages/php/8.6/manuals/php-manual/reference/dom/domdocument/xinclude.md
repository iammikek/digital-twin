<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/xinclude.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::xinclude

Substitutes XIncludes in a DOMDocument Object

# Description

    int DOMDocument::xinclude([int $options = 0])

This method substitutes [XIncludes](https://www.w3.org/TR/xinclude/) in a DOMDocument object.

> [!NOTE]
> Due to libxml2 automatically resolving entities, this method will produce unexpected results if the included XML file have an attached DTD.

> [!WARNING]
> Avoid calling this method on untrusted XML, as XIncludes can include files from external websites (when the `href` attribute is a URL) or arbitrary local files (when the `href` attribute uses `file://`).

# Parameters

`options`  

# Return Values

Returns the number of XIncludes in the document, -1 if some processing failed, or `false` if there were no substitutions.

# Examples

<div class="example">

<div class="title">

DOMDocument::xinclude() example

</div>

```
<?php

$xml = <<<EOD
<?xml version="1.0" ?>
<chapter xmlns:xi="http://www.w3.org/2001/XInclude">
 <title>Books of the other guy..</title>
 <para>
  <xi:include href="examples/book.xml">
   <xi:fallback>
    <error>xinclude: book.xml not found</error>
   </xi:fallback>
  </xi:include>
 </para>
</chapter>
EOD;

$dom = new DOMDocument;

// let's have a nice output
$dom->preserveWhiteSpace = false;
$dom->formatOutput = true;

// load the XML string defined above
$dom->loadXML($xml);

// substitute xincludes
$dom->xinclude();

echo $dom->saveXML();

?>

    
```

```
<?xml version="1.0"?>
<chapter xmlns:xi="http://www.w3.org/2001/XInclude">
  <title>Books of the other guy..</title>
  <para>
    <row xml:base="/home/didou/book.xml">
       <entry>The Grapes of Wrath</entry>
       <entry>John Steinbeck</entry>
       <entry>en</entry>
       <entry>0140186409</entry>
      </row>
    <row xml:base="/home/didou/book.xml">
       <entry>The Pearl</entry>
       <entry>John Steinbeck</entry>
       <entry>en</entry>
       <entry>014017737X</entry>
      </row>
    <row xml:base="/home/didou/book.xml">
       <entry>Samarcande</entry>
       <entry>Amine Maalouf</entry>
       <entry>fr</entry>
       <entry>2253051209</entry>
      </row>
  </para>
</chapter>

    
```

</div>
