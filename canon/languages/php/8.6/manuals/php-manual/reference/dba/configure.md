<!-- Source: PHP Documentation, php/doc-en, reference/dba/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

By using the `--enable-dba=shared` configuration option you can build a dynamic loadable module to enable PHP for basic support of dbm-style databases. You also have to add support for at least one of the following handlers by specifying the `--with-XXXX` or `--enable-XXXX` configure switch to your PHP configure line.

> [!WARNING]
> After configuring and compiling PHP you must execute the following test from commandline: `php run-tests.php ext/dba`. This shows whether your combination of handlers works. Most problematic are `dbm` and `ndbm` which conflict with many installations. The reason for this is that on several systems these libraries are part of more than one other library. The configuration test only prevents you from configuring malfunctioning single handlers but not combinations.

<table>
<caption>Supported DBA handlers</caption>
<thead>
<tr>
<th>Handler</th>
<th>Configure Switch</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>dbm</code></td>
<td><p>To enable support for dbm add <code role="configure">--with-dbm[=DIR]</code>.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>dbm normally is a wrapper which often results in failures. This means you should only use dbm if you are sure it works and if you really need this format.</p>
</div></td>
</tr>
<tr>
<td><code>ndbm</code></td>
<td><p>To enable support for ndbm add <code role="configure">--with-ndbm[=DIR]</code>.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>ndbm normally is a wrapper which often results in failures. This means you should only use ndbm if you are sure it works and if you really need this format.</p>
</div></td>
</tr>
<tr>
<td><code>gdbm</code></td>
<td>To enable support for gdbm add <code role="configure">--with-gdbm[=DIR]</code>.</td>
</tr>
<tr>
<td><code>db2</code></td>
<td><p>To enable support for Oracle Berkeley DB 2 add <code role="configure">--with-db2[=DIR]</code>.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>db2 conflicts with db3 and db4.</p>
</div></td>
</tr>
<tr>
<td><code>db3</code></td>
<td><p>To enable support for Oracle Berkeley DB 3 add <code role="configure">--with-db3[=DIR]</code>.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>db3 conflicts with db2 and db4.</p>
</div></td>
</tr>
<tr>
<td><code>db4</code></td>
<td><p>To enable support for Oracle Berkeley DB 4 or 5 add <code role="configure">--with-db4[=DIR]</code>.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>db4 conflicts with db2 and db3.</p>
</div>
<div class="note">
<div class="title">
&#10;</div>
<p>The db libraries with versions 4.1 through 4.1.24 cannot be used in any PHP version.</p>
<p>Support for BDB 5 was added in PHP 5.3.3.</p>
</div></td>
</tr>
<tr>
<td><code>cdb</code></td>
<td><p>To enable support for cdb add <code role="configure">--with-cdb[=DIR]</code>.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>You can omit DIR to use the bundled cdb library that adds the cdb_make handler which allows creation of cdb files and allows to access cdb files on the network using PHP's streams.</p>
</div></td>
</tr>
<tr>
<td><code>flatfile</code></td>
<td><p>To enable support for flatfile add <code role="configure">--enable-flatfile</code>. Before PHP 5.2.1 the <code role="configure">--with-flatfile</code> had to be used instead.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>This was added to add compatibility with deprecated <code>dbm</code> extension. Use this handler only when you cannot install one of the libraries required by the other handlers and when you cannot use bundled cdb handler.</p>
</div></td>
</tr>
<tr>
<td><code>inifile</code></td>
<td><p>To enable support for <code>inifile</code> add <code role="configure">--enable-inifile</code>. Before PHP 5.2.1 the <code role="configure">--with-inifile</code> had to be used instead.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>This was added to allow to read and set microsoft style <code>.ini</code> files (like the <code>php.ini</code> file).</p>
</div></td>
</tr>
<tr>
<td><code>qdbm</code></td>
<td><p>To enable support for qdbm add <code role="configure">--with-qdbm[=DIR]</code>.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>qdbm conflicts with dbm and gdbm.</p>
</div>
<div class="note">
<div class="title">
&#10;</div>
<p>The qdbm library can be downloaded from <a href="https://fallabs.com/qdbm/index.html">https://fallabs.com/qdbm/index.html</a>.</p>
</div></td>
</tr>
<tr>
<td><code>tcadb</code></td>
<td><p>To enable support for Tokyo Cabinet add <code role="configure">--with-tcadb[=DIR]</code>.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>The Tokyo Cabinet library can be downloaded from <a href="https://fallabs.com/tokyocabinet/">https://fallabs.com/tokyocabinet/</a>.</p>
</div></td>
</tr>
<tr>
<td><code>lmdb</code></td>
<td><p>To enable support for the Lightning Memory-Mapped Database add <code role="configure">--with-lmdb[=DIR]</code>.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>This was added in PHP 7.2.0. The Lightning Memory-Mapped Database library can be downloaded from <a href="https://symas.com/lmdb/">https://symas.com/lmdb/</a>.</p>
</div></td>
</tr>
</tbody>
</table>
