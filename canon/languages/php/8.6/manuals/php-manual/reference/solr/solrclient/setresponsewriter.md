<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrclient/setresponsewriter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrClient::setResponseWriter

Sets the response writer used to prepare the response from Solr

# Description

    void SolrClient::setResponseWriter(string $responseWriter)

Sets the response writer used to prepare the response from Solr

# Parameters

`responseWriter`  
One of the following:

json

phps

xml

# Return Values

# Examples

<div class="example">

<div class="title">

SolrClient::setResponseWriter example

</div>

```
<?php

// This is my custom class for objects
class SolrClass
{
   public $_properties = array();

   public function __get($property_name) {
      
      if (property_exists($this, $property_name)) {
      
          return $this->$property_name;
      
      } else if (isset($_properties[$property_name])) {
      
          return $_properties[$property_name];
      }
      
      return null;
   }
}

$options = array
(
  'hostname' => 'localhost',
  'port' => 8983,
  'path' => '/solr/core1'
);

$client = new SolrClient($options);

$client->setResponseWriter("json");

//$response = $client->ping();

$query = new SolrQuery();

$query->setQuery("*:*");

$query->set("objectClassName", "SolrClass");

$query->set("objectPropertiesStorageMode", 1); // 0 for independent properties, 1 for combined

try
{

$response = $client->query($query);

$resp = $response->getResponse();

print_r($response);

print_r($resp);

} catch (Exception $e) {

print_r($e);

}

?>

    
```

</div>
