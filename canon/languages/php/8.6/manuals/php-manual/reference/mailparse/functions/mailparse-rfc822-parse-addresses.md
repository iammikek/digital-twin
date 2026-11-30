<!-- Source: PHP Documentation, php/doc-en, reference/mailparse/functions/mailparse-rfc822-parse-addresses.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mailparse_rfc822_parse_addresses

Parse RFC 822 compliant addresses

# Description

    array mailparse_rfc822_parse_addresses(string $addresses)

Parses a [RFC 822](https://datatracker.ietf.org/doc/html/rfc822) compliant recipient list, such as that found in the `To:` header.

# Parameters

`addresses`  
A string containing addresses, like in: `Wez Furlong <wez@example.com>, doe@example.com`

> [!NOTE]
> This string must not include the header name.

# Return Values

Returns an array of associative arrays with the following keys for each recipient:

|  |  |
|----|----|
| `display` | The recipient name, for display purpose. If this part is not set for a recipient, this key will hold the same value as `address`. |
| `address` | The email address |
| `is_group` | `true` if the recipient is a newsgroup, `false` otherwise. |

# Examples

<div class="example">

<div class="title">

`mailparse_rfc822_parse_addresses` example

</div>

```
<?php

$to = 'Wez Furlong <wez@example.com>, doe@example.com';
var_dump(mailparse_rfc822_parse_addresses($to));

?>

   
```

    array(2) {
      [0]=>
      array(3) {
        ["display"]=>
        string(11) "Wez Furlong"
        ["address"]=>
        string(15) "wez@example.com"
        ["is_group"]=>
        bool(false)
      }
      [1]=>
      array(3) {
        ["display"]=>
        string(15) "doe@example.com"
        ["address"]=>
        string(15) "doe@example.com"
        ["is_group"]=>
        bool(false)
      }
    }

       

</div>
