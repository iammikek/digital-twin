<!-- Source: PHP Documentation, php/doc-en, reference/dom/domxpath/quote.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMXPath::quote

Quotes a string for use in an XPath expression

# Description

    string DOMXPath::quote(string $str)

Quotes `str` for use in an XPath expression.

# Parameters

`str`  
The string to quote.

# Return Values

Returns a quoted string to be used in an XPath expression.

# Examples

<div class="example">

<div class="title">

Matching attribute value with quotes

</div>

```
<?php
$doc = new DOMDocument;
$doc->loadXML(<<<XML
<books>
    <book name="'quoted' name">Book title</book>
</books>
XML);

$xpath = new DOMXPath($doc);

$query = "//book[@name=" . DOMXPath::quote("'quoted' name") . "]";
echo $query, "\n";

$entries = $xpath->query($query);

foreach ($entries as $entry) {
    echo "Found ", $entry->textContent, "\n";
}
?>

   
```

    //book[@name="'quoted' name"]
    Found Book title

       

Mixed quote types are also supported:

```
<?php
echo DOMXPath::quote("'different' \"quote\" styles");
?>

   
```

    concat("'different' ",'"quote" styles')

       

</div>

# See Also

DOMXPath::evaluate, DOMXPath::query
