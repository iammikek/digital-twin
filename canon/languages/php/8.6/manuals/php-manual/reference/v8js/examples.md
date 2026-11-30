<!-- Source: PHP Documentation, php/doc-en, reference/v8js/examples.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Examples

Basic usage

<div class="example">

<div class="title">

Basic Javascript execution

</div>

```
<?php

$v8 = new V8Js();

/* basic.js */
$JS = <<< EOT
len = print('Hello' + ' ' + 'World!' + "\\n");
len;
EOT;

try {
  var_dump($v8->executeString($JS, 'basic.js'));
} catch (V8JsException $e) {
  var_dump($e);
}

?>

  
```

    Hello World!
    int(13)

      

</div>
