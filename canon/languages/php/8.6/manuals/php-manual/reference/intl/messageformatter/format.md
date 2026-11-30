<!-- Source: PHP Documentation, php/doc-en, reference/intl/messageformatter/format.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MessageFormatter::format

msgfmt_format

Format the message

# Description

    string MessageFormatter::format(array $values)

    string msgfmt_format(MessageFormatter $formatter, array $values)

Format the message by substituting the data into the format string according to the locale rules

# Parameters

`formatter`  
The message formatter

`values`  
Arguments to insert into the format string

# Return Values

The formatted string, or `false` if an error occurred

# Examples

<div class="example">

<div class="title">

`msgfmt_format` example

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

`msgfmt_create`, `msgfmt_parse`, `msgfmt_format_message`, `msgfmt_get_error_code`, `msgfmt_get_error_message`
