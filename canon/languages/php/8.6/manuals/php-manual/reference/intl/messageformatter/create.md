<!-- Source: PHP Documentation, php/doc-en, reference/intl/messageformatter/create.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MessageFormatter::create

MessageFormatter::\_\_construct

msgfmt_create

Constructs a new Message Formatter

# Description

(method)

    MessageFormatter MessageFormatter::create(string $locale, string $pattern)

(constructor):

<div data-wrapper="1" role="MessageFormatter">

public

</div>

<div data-wrapper="1" role="MessageFormatter">

MessageFormatter::\_\_construct

</div>

<div data-wrapper="1" role="MessageFormatter">

string

</div>

<div data-wrapper="1" role="MessageFormatter">

locale

</div>

<div data-wrapper="1" role="MessageFormatter">

string

</div>

<div data-wrapper="1" role="MessageFormatter">

pattern

</div>

    MessageFormatter msgfmt_create(string $locale, string $pattern)

Constructs a new Message Formatter

# Parameters

`locale`  
The locale to use when formatting arguments

`pattern`  
The pattern string to stick arguments into. The pattern uses an 'apostrophe-friendly' syntax; see [Quoting/Escaping](https://unicode-org.github.io/icu/userguide/format_parse/messages/#quotingescaping) for details.

# Return Values

The formatter `object`, or `null` on failure.

# Errors/Exceptions

When invoked as constructor, on failure an `IntlException` is thrown.

# Examples

<div class="example">

<div class="title">

`msgfmt_create` example

</div>

```
<?php
$fmt = msgfmt_create("en_US", "{0,number,integer} monkeys on {1,number,integer} trees make {2,number} monkeys per tree");
echo msgfmt_format($fmt, array(4560, 123, 4560/123));
$fmt = msgfmt_create("de", "{0,number,integer} Affen auf {1,number,integer} Bäumen sind {2,number} Affen pro Baum");
echo msgfmt_format($fmt, array(4560, 123, 4560/123));
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
$fmt = new MessageFormatter("en_US", "{0,number,integer} monkeys on {1,number,integer} trees make {2,number} monkeys per tree");
echo $fmt->format(array(4560, 123, 4560/123));
$fmt = new MessageFormatter("de", "{0,number,integer} Affen auf {1,number,integer} Bäumen sind {2,number} Affen pro Baum");
echo $fmt->format(array(4560, 123, 4560/123));
?>

   
```

</div>

       
    4,560 monkeys on 123 trees make 37.073 monkeys per tree
    4.560 Affen auf 123 Bäumen sind 37,073 Affen pro Baum

      

# See Also

`msgfmt_format`, `msgfmt_parse`, `msgfmt_get_error_code`, `msgfmt_get_error_message`
