<!-- Source: PHP Documentation, php/doc-en, reference/varnish/varnishadmin/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

VarnishAdmin::\_\_construct

VarnishAdmin constructor

# Description

    VarnishAdmin::__construct([array $args])

# Parameters

`args`  
Configuration arguments. The possible keys are: VARNISH_CONFIG_IDENT - local varnish instance ident VARNISH_CONFIG_HOST - varnish instance ip VARNISH_CONFIG_PORT - varnish instance port VARNISH_CONFIG_SECRET - varnish instance secret VARNISH_CONFIG_TIMEOUT - connection read timeout VARNISH_CONFIG_COMPAT - varnish major version compatibility

# Return Values

# Examples

<div class="example">

<div class="title">

`VarnishAdmin::__construct` example

</div>

```
<?php
    $args = array(
        VARNISH_CONFIG_HOST => "::1",
        VARNISH_CONFIG_PORT => 6082,
        VARNISH_CONFIG_SECRET => "5174826b-8595-4958-aa7a-0609632ad7ca",
        VARNISH_CONFIG_TIMEOUT => 300,
    );
    $va = new VarnishAdmin($args);
?>

   
```

</div>
