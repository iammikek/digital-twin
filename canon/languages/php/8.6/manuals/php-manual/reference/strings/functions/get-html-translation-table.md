<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/get-html-translation-table.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

get_html_translation_table

Returns the translation table used by

htmlspecialchars

and

htmlentities

# Description

    array get_html_translation_table([int $table = HTML_SPECIALCHARS], [int $flags = ENT_QUOTES | ENT_SUBSTITUTE | ENT_HTML401], [string $encoding = "UTF-8"])

`get_html_translation_table` will return the translation table that is used internally for `htmlspecialchars` and `htmlentities`.

> [!NOTE]
> Special characters can be encoded in several ways. E.g. `"` can be encoded as `&quot;`, `&#34;` or `&#x22;`. `get_html_translation_table` returns only the form used by `htmlspecialchars` and `htmlentities`.

# Parameters

`table`  
Which table to return. Either `HTML_ENTITIES` or `HTML_SPECIALCHARS`.

`flags`  
A bitmask of one or more of the following flags, which specify which quotes the table will contain as well as which document type the table is for. The default is `ENT_QUOTES | ENT_SUBSTITUTE | ENT_HTML401`.

| Constant Name | Description |
|----|----|
| `ENT_COMPAT` | Table will contain entities for double-quotes, but not for single-quotes. |
| `ENT_QUOTES` | Table will contain entities for both double and single quotes. |
| `ENT_NOQUOTES` | Table will neither contain entities for single quotes nor for double quotes. |
| `ENT_SUBSTITUTE` | Replace invalid code unit sequences with a Unicode Replacement Character U+FFFD (UTF-8) or \&#xFFFD; (otherwise) instead of returning an empty string. |
| `ENT_HTML401` | Table for HTML 4.01. |
| `ENT_XML1` | Table for XML 1. |
| `ENT_XHTML` | Table for XHTML. |
| `ENT_HTML5` | Table for HTML 5. |

Available `flags` constants

`encoding`  
Encoding to use. If omitted, the default value for this argument is UTF-8.

# Return Values

Returns the translation table as an array, with the original characters as keys and entities as values.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | `flags` changed from `ENT_COMPAT` to `ENT_QUOTES` \| `ENT_SUBSTITUTE` \| `ENT_HTML401`. |

# Examples

<div class="example">

<div class="title">

Translation Table Example

</div>

```
<?php
var_dump(get_html_translation_table(HTML_ENTITIES, ENT_QUOTES | ENT_HTML5));
?>

    
```

    array(1510) {
      ["
    "]=>
      string(9) ""
      ["!"]=>
      string(6) ""
      ["""]=>
      string(6) "&quot;"
      ["#"]=>
      string(5) ""
      ["$"]=>
      string(8) ""
      ["%"]=>
      string(8) ""
      ["&"]=>
      string(5) "&amp;"
      ["'"]=>
      string(6) "&apos;"
      // ...
    }

        

</div>

# See Also

`htmlspecialchars`, `htmlentities`, `html_entity_decode`
