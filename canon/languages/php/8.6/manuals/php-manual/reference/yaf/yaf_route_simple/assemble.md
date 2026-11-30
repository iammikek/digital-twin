<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_route_simple/assemble.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Route_Simple::assemble

Assemble a url

# Description

    string Yaf_Route_Simple::assemble(array $info, [array $query])

Assemble a url.

# Parameters

`info`  

`query`  

# Return Values

Returns a `string`.

# Errors/Exceptions

Throws `Yaf_Exception_TypeError` if `info` keys `':c'` or `':a'` are not set.

# Examples

<div class="example">

<div class="title">

`Yaf_Route_Simple::assemble`example

</div>

```
<?php

$router = new Yaf_Router();

$route  = new Yaf_Route_Simple('m', 'c', 'a');

$router->addRoute("simple", $route);

var_dump($router->getRoute('simple')->assemble(
            array(
                ':a' => 'yafaction',
                'tkey' => 'tval',
                ':c' => 'yafcontroller',
                ':m' => 'yafmodule'
                ),
            array(
                'tkey1' => 'tval1',
                'tkey2' => 'tval2'
                )
            ));

   
```

    string(64) "?m=yafmodule&c=yafcontroller&a=yafaction&tkey1=tval1&tkey2=tval2"

       

</div>
