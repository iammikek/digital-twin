<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/iptcparse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

iptcparse

Parse a binary IPTC block into single tags

# Description

    array iptcparse(string $iptc_block)

Parses an [IPTC](https://www.iptc.org/) block into its single tags.

# Parameters

`iptc_block`  
A binary IPTC block.

# Return Values

Returns an array using the tagmarker as an index and the value as the value. It returns `false` on error or if no IPTC data was found.

# Examples

<div class="example">

<div class="title">

iptcparse() used together with `getimagesize`

</div>

```
<?php
$size = getimagesize('./test.jpg', $info);
if(isset($info['APP13']))
{
    $iptc = iptcparse($info['APP13']);
    var_dump($iptc);
}
?>

    
```

</div>

# Notes
