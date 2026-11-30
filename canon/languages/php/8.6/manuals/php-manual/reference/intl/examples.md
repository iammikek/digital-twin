<!-- Source: PHP Documentation, php/doc-en, reference/intl/examples.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Examples

## Basic usage of this extension

Each module provides two kind of APIs: a procedural one and an object oriented one. Both are actually identical and described in the corresponding document.

> [!NOTE]
> All input strings must be in UTF-8 encoding. All output strings are also in UTF-8.

<div class="example">

<div class="title">

Example of using the procedural API

</div>

```
<?php
$coll  = collator_create('en_US');
$result = collator_compare($coll, "string#1", "string#2");
?>

   
```

</div>

<div class="example">

<div class="title">

Example of using the object-oriented API

</div>

```
<?php
$coll = new Collator('en_US');
$al   = $coll->getLocale(Locale::ACTUAL_LOCALE);
echo "Actual locale: $al\n";

$formatter = new NumberFormatter('en_US', NumberFormatter::DECIMAL);
echo $formatter->format(1234567);
?>

   
```

</div>
