<!-- Source: PHP Documentation, php/doc-en, reference/intl/messageformatter/get-locale.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MessageFormatter::getLocale

msgfmt_get_locale

Get the locale for which the formatter was created

# Description

    string MessageFormatter::getLocale()

    string msgfmt_get_locale(MessageFormatter $formatter)

Get the locale for which the formatter was created.

# Parameters

`formatter`  
The formatter resource

# Return Values

The locale name

# Examples

<div class="example">

<div class="title">

`msgfmt_get_locale` example

</div>

```
<?php
$fmt = msgfmt_create('en_US', "Number {0,number}");
echo msgfmt_get_locale($fmt);
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
$fmt = new MessageFormatter('en_US', "Number {0,number}");
echo $fmt->getLocale();
?>

   
```

</div>

    en_US

      

# See Also

`msgfmt_create`
