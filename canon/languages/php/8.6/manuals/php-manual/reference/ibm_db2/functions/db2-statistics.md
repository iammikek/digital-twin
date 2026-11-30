<!-- Source: PHP Documentation, php/doc-en, reference/ibm_db2/functions/db2-statistics.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

db2_statistics

Returns a result set listing the index and statistics for a table

# Description

    resource db2_statistics(resource $connection, string $qualifier, string $schema, string $table_name, bool $unique)

Returns a result set listing the index and statistics for a table.

# Parameters

`connection`  
A valid connection to an IBM DB2, Cloudscape, or Apache Derby database.

`qualifier`  
A qualifier for DB2 databases running on OS/390 or z/OS servers. For other databases, pass `null` or an empty string.

`schema`  
The schema that contains the targeted table. If this parameter is `null`, the statistics and indexes are returned for the schema of the current user.

`table_name`  
The name of the table.

`unique`  
When `unique` is `true`, the information for all indexes in the table are returned. Otherwise, only the information for unique indexes in the table are returned.

# Return Values

Returns a statement resource with a result set containing rows describing the statistics and indexes for the base tables matching the specified parameters. The rows are composed of the following columns:

<table>
<thead>
<tr>
<th>Column name</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>TABLE_CAT</td>
<td>The catalog that contains the table. The value is <code>null</code> if this table does not have catalogs.</td>
</tr>
<tr>
<td>TABLE_SCHEM</td>
<td>Name of the schema that contains the table.</td>
</tr>
<tr>
<td>TABLE_NAME</td>
<td>Name of the table.</td>
</tr>
<tr>
<td>NON_UNIQUE</td>
<td><p>An integer value representing whether the index prohibits unique values, or whether the row represents statistics on the table itself:</p>
<table>
<thead>
<tr>
<th>Return value</th>
<th>Parameter type</th>
</tr>
</thead>
<tbody>
<tr>
<td>0 (SQL_FALSE)</td>
<td>The index allows duplicate values.</td>
</tr>
<tr>
<td>1 (SQL_TRUE)</td>
<td>The index values must be unique.</td>
</tr>
<tr>
<td><code>null</code></td>
<td>This row is statistics information for the table itself.</td>
</tr>
</tbody>
</table></td>
</tr>
<tr>
<td>INDEX_QUALIFIER</td>
<td>A string value representing the qualifier that would have to be prepended to INDEX_NAME to fully qualify the index.</td>
</tr>
<tr>
<td>INDEX_NAME</td>
<td>A string representing the name of the index.</td>
</tr>
<tr>
<td>TYPE</td>
<td><p>An integer value representing the type of information contained in this row of the result set:</p>
<table>
<thead>
<tr>
<th>Return value</th>
<th>Parameter type</th>
</tr>
</thead>
<tbody>
<tr>
<td>0 (SQL_TABLE_STAT)</td>
<td>The row contains statistics about the table itself.</td>
</tr>
<tr>
<td>1 (SQL_INDEX_CLUSTERED)</td>
<td>The row contains information about a clustered index.</td>
</tr>
<tr>
<td>2 (SQL_INDEX_HASH)</td>
<td>The row contains information about a hashed index.</td>
</tr>
<tr>
<td>3 (SQL_INDEX_OTHER)</td>
<td>The row contains information about a type of index that is neither clustered nor hashed.</td>
</tr>
</tbody>
</table></td>
</tr>
<tr>
<td>ORDINAL_POSITION</td>
<td>The 1-indexed position of the column in the index. <code>null</code> if the row contains statistics information about the table itself.</td>
</tr>
<tr>
<td>COLUMN_NAME</td>
<td>The name of the column in the index. <code>null</code> if the row contains statistics information about the table itself.</td>
</tr>
<tr>
<td>ASC_OR_DESC</td>
<td><code>A</code> if the column is sorted in ascending order, <code>D</code> if the column is sorted in descending order, <code>null</code> if the row contains statistics information about the table itself.</td>
</tr>
<tr>
<td>CARDINALITY</td>
<td><p>If the row contains information about an index, this column contains an integer value representing the number of unique values in the index.</p>
<p>If the row contains information about the table itself, this column contains an integer value representing the number of rows in the table.</p></td>
</tr>
<tr>
<td>PAGES</td>
<td><p>If the row contains information about an index, this column contains an integer value representing the number of pages used to store the index.</p>
<p>If the row contains information about the table itself, this column contains an integer value representing the number of pages used to store the table.</p></td>
</tr>
<tr>
<td>FILTER_CONDITION</td>
<td>Always returns <code>null</code>.</td>
</tr>
</tbody>
</table>

# See Also

db2_column_privileges

db2_columns

db2_foreign_keys

db2_primary_keys

db2_procedure_columns

db2_procedures

db2_special_columns

db2_table_privileges

db2_tables
