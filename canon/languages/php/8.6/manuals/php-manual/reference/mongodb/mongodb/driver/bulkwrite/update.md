<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/bulkwrite/update.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\BulkWrite::update

Add an update operation to the bulk

# Description

    void MongoDB\Driver\BulkWrite::update(array $filter, array $newObj, [array $updateOptions = null])

Adds an update operation to the `MongoDB\Driver\BulkWrite`.

# Parameters

`newObj` (`arrayobject`)  
A document containing either update operators (e.g. `$set`), a replacement document (i.e. *only* `field:value` expressions), or an [aggregation pipeline](https://www.mongodb.com/docs/manual/reference/command/update/#update-with-an-aggregation-pipeline).

`updateOptions`  
<table>
<caption>updateOptions</caption>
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
<td>arrayFilters</td>
<td><code>array</code></td>
<td><p>An array of filter documents that determines which array elements to modify for an update operation on an array field. See <a href="https://www.mongodb.com/docs/manual/reference/command/update/#update-command-arrayfilters">Specify arrayFilters for Array Update Operations</a> in the MongoDB manual for more information.</p>
<p>This option is available in MongoDB 3.6+ and will result in an exception at execution time if specified for an older server version.</p></td>
<td></td>
</tr>
<tr>
<td>hint</td>
<td><code>stringarrayobject</code></td>
<td><p>Index specification. Specify either the index name as a string or the index key pattern. If specified, then the query system will only consider plans using the hinted index.</p>
<p>This option is available in MongoDB 4.2+ and will result in an exception at execution time if specified for an older server version.</p></td>
<td></td>
</tr>
<tr>
<td>multi</td>
<td><code>bool</code></td>
<td>Update only the first matching document if <code>false</code>, or all matching documents <code>true</code>. This option cannot be <code>true</code> if <code>newObj</code> is a replacement document.</td>
<td><code>false</code></td>
</tr>
<tr>
<td>sort</td>
<td><code>arrayobject</code></td>
<td><p>Specify which document the operation updates if the query matches multiple documents. The first document matched by the sort order will be updated.</p>
<p>This option cannot be used if <code>"multi"</code> is <code>true</code>.</p>
<p>This option is available in MongoDB 8.0+ and will result in an exception at execution time if specified for an older server version.</p></td>
<td></td>
</tr>
<tr>
<td>upsert</td>
<td><code>bool</code></td>
<td>If <code>filter</code> does not match an existing document, insert a <em>single</em> document. The document will be created from <code>newObj</code> if it is a replacement document (i.e. no update operators); otherwise, the operators in <code>newObj</code> will be applied to <code>filter</code> to create the new document.</td>
<td><code>false</code></td>
</tr>
</tbody>
</table>

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.21.0 | Added the `"sort"` option. |
| PECL mongodb 1.7.0 | Added the `"hint"` option. |
| PECL mongodb 1.6.0 | The `newObj` parameter now accepts an aggregation pipeline. This feature requires MongoDB 4.2+ and will result in an exception at execution time if specified for an older server version. |
| PECL mongodb 1.5.0 | Using the `"arrayFilters"` option will result in an exception at execution time if unsupported by the server. Previously, no exception would be thrown and the option may have been ignored. |
| PECL mongodb 1.4.0 | Added the `"arrayFilters"` option. |
| PECL mongodb 1.2.0 | Added the `"collation"` option. |

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\BulkWrite::update` example

</div>

```
<?php

$bulk = new MongoDB\Driver\BulkWrite;
$bulk->update(
    ['x' => 2],
    ['$set' => ['y' => 3]],
    ['multi' => false, 'upsert' => false]
);

$manager = new MongoDB\Driver\Manager('mongodb://localhost:27017');
$result = $manager->executeBulkWrite('db.collection', $bulk);

?>

   
```

</div>

# See Also

MongoDB\Driver\Manager::executeBulkWrite

MongoDB\Driver\WriteResult
