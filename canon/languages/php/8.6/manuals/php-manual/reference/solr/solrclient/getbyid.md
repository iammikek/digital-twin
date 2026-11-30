<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrclient/getbyid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrClient::getById

Get Document By Id. Utilizes Solr Realtime Get (RTG)

# Description

    SolrQueryResponse SolrClient::getById(string $id)

Get Document By Id. Utilizes Solr Realtime Get (RTG).

# Parameters

`id`  
Document ID

# Return Values

`SolrQueryResponse`

# Examples

<div class="example">

<div class="title">

`SolrClient::getById` example

</div>

```
<?php

include "bootstrap.php";

$options = array
(
    'hostname' => SOLR_SERVER_HOSTNAME,
    'login'    => SOLR_SERVER_USERNAME,
    'password' => SOLR_SERVER_PASSWORD,
    'port'     => SOLR_SERVER_PORT,
    'path'     => SOLR_SERVER_PATH
);

$client = new SolrClient($options);
$response = $client->getById('GB18030TEST');
print_r($response->getResponse());

?>

   
```

    SolrObject Object
    (
        [doc] => SolrObject Object
            (
                [id] => GB18030TEST
                [name] => Array
                    (
                        [0] => Test with some GB18030 encoded characters
                    )

                [features] => Array
                    (
                        [0] => No accents here
                        [1] => 这是一个功能
                        [2] => This is a feature (translated)
                        [3] => 这份文件是很有光泽
                        [4] => This document is very shiny (translated)
                    )

                [price] => Array
                    (
                        [0] => 0
                    )

                [inStock] => Array
                    (
                        [0] => 1
                    )

                [_version_] => 1510294336239042560
            )

    )

       

</div>

# See Also

SolrClient::getByIds
