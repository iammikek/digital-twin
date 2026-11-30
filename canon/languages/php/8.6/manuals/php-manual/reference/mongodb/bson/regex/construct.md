<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/regex/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Regex::\_\_construct

Construct a new Regex

# Description

    MongoDB\BSON\Regex::__construct(string $pattern, [string $flags = ""])

# Parameters

`pattern` (`string`)  
The regular expression pattern.

> [!NOTE]
> The pattern should not be wrapped with delimiter characters.

`flags` (`string`)  
The [regular expression flags](https://www.mongodb.com/docs/manual/reference/operator/query/regex/#op._S_options). Characters in this argument will be sorted alphabetically.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\InvalidArgumentException

if

pattern

or

flags

contain null bytes.

# Changelog

<table>
<thead>
<tr>
<th>Version</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>PECL mongodb 1.2.0</td>
<td><p>The <code>flags</code> argument is optional and defaults to an empty string.</p>
<p>Characters in the <code>flags</code> argument will be sorted alphabetically when a Regex is constructed. Previously, the characters were stored in the order provided.</p>
<p><code>MongoDB\Driver\Exception\InvalidArgumentException</code> is thrown if <code>pattern</code> or <code>flags</code> contain null bytes. Previously, values would be truncated at the first null byte.</p></td>
</tr>
</tbody>
</table>

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Regex::__construct` example

</div>

```
<?php

$regex = new MongoDB\BSON\Regex('^foo', 'i');
var_dump($regex);

?>

   
```

    object(MongoDB\BSON\Regex)#1 (2) {
      ["pattern"]=>
      string(4) "^foo"
      ["flags"]=>
      string(1) "i"
    }

       

</div>

# See Also

BSON Types

Supported regular expression flags
