<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-context-set-options.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_context_set_options

Sets options on the specified context

# Description

    true stream_context_set_options(resource $context, array $options)

Sets options on the specified context.

# Parameters

`context`  
The stream or context resource to apply the options to.

`options`  
The options to set for `context`.

> [!NOTE]
> `options` must be an associative `array` of associative arrays in the format `$array['wrapper']['option'] = $value`.
>
> Refer to [context options and parameters](#context) for a listing of stream options.

# Return Values

# Errors/Exceptions

Throws a TypeError if `context` is not a valid stream or stream context `resource`.

Throws a ValueError if `options` is not of the form `$arr['wrapper']['option'] = $value`, that is, if one of its elements is not an array or has an integer key.

# Examples

<div class="example">

<div class="title">

`stream_context_set_options` example

</div>

```
<?php

$context = stream_context_create();

$options = [
    'http' => [
        'protocol_version' => 1.1,
        'user_agent' => 'PHPT Agent',
    ],
];

stream_context_set_options($context, $options);
var_dump(stream_context_get_options($context));
?>

    
```

    array(1) {
      ["http"]=>
      array(2) {
        ["protocol_version"]=>
        float(1.1)
        ["user_agent"]=>
        string(10) "PHPT Agent"
      }
    }

        

</div>

# See Also

`stream_context_set_option`
