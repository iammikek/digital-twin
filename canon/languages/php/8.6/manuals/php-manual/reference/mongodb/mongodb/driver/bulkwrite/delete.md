<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/bulkwrite/delete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\BulkWrite::delete

Add a delete operation to the bulk

# Description

    void MongoDB\Driver\BulkWrite::delete(array $filter, [array $deleteOptions = null])

Adds a delete operation to the `MongoDB\Driver\BulkWrite`.

# Parameters

`deleteOptions`  
<table>
<caption>deleteOptions</caption>
<thead>
<tr>
<th>Option</th>
<th>Type</th>
<th>Description</th>
<th>Default</th>
</tr>
</thead>
<tbody>
<tr>
<td>hint</td>
<td><code>stringarrayobject</code></td>
<td><p>Index specification. Specify either the index name as a string or the index key pattern. If specified, then the query system will only consider plans using the hinted index.</p>
<p>This option is available in MongoDB 4.4+ and will result in an exception at execution time if specified for an older server version.</p></td>
<td></td>
</tr>
<tr>
<td>limit</td>
<td><code>bool</code></td>
<td>Delete all matching documents (<code>false</code>), or only the first matching document (<code>true</code>)</td>
<td><code>false</code></td>
</tr>
</tbody>
</table>

# Return Values

# Errors/Exceptions

# Changelog

| Version            | Description                     |
|--------------------|---------------------------------|
| PECL mongodb 1.8.0 | Added the `"hint"` option.      |
| PECL mongodb 1.2.0 | Added the `"collation"` option. |

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\BulkWrite::delete` example

</div>

```
<?php

$bulk = new MongoDB\Driver\BulkWrite;
$bulk->delete(['x' => 1], ['limit' => 1]);
$bulk->delete(['x' => 2], ['limit' => 0]);

$manager = new MongoDB\Driver\Manager('mongodb://localhost:27017');
$result = $manager->executeBulkWrite('db.collection', $bulk);

?>

   
```

</div>

# See Also

MongoDB\Driver\Manager::executeBulkWrite

MongoDB\Driver\WriteResult
