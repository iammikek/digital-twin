<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/manager/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Manager::\_\_construct

Create new MongoDB Manager

# Description

    MongoDB\Driver\Manager::__construct([string $uri = null], [array $uriOptions = null], [array $driverOptions = null])

Constructs a new `MongoDB\Driver\Manager` object with the specified options.

> [!NOTE]
> Per the [Server Discovery and Monitoring Specification](https://github.com/mongodb/specifications/blob/master/source/server-discovery-and-monitoring/server-discovery-and-monitoring.md#single-threaded-client-construction), this constructor performs no I/O. Connections will be initialized on demand, when the first operation is executed.

> [!NOTE]
> When specifying any SSL or TLS URI options via the connection string or `uriOptions` parameter, the extension will implicitly enable TLS for its connections. To avoid this, either explicitly disable the `tls` option or don't specify any TLS options.

# Parameters

`uri`  
A [mongodb://](https://www.mongodb.com/docs/manual/reference/connection-string/) connection URI:

```
mongodb://[username:password@]host1[:port1][,host2[:port2],...[,hostN[:portN]]][/[defaultAuthDb][?options]]

     
```

Defaults to `"mongodb://127.0.0.1:27017"` if unspecified.

For details on supported URI options, see [Connection String Options](https://www.mongodb.com/docs/manual/reference/connection-string/#connections-connection-options) in the MongoDB manual. [Connection pool options](https://www.mongodb.com/docs/manual/reference/connection-string/#connection-pool-options) are not supported, as the extension does not implement connection pools.

The `uri` is a URL, hence any special characters in its components need to be URL encoded according to [RFC 3986](https://datatracker.ietf.org/doc/html/rfc3986). This is particularly relevant to the username and password, which can often include special characters such as `@`, `:`, or `%`. When connecting via a Unix domain socket, the socket path may contain special characters such as slashes and must be encoded. The `rawurlencode` function may be used to encode constituent parts of the URI.

The `defaultAuthDb` component may be used to specify the database name associated with the user's credentials; however the `authSource` URI option will take priority if specified. If neither `defaultAuthDb` nor `authSource` are specified, the `admin` database will be used by default. The `defaultAuthDb` component has no effect in the absence of user credentials.

`uriOptions`  
Additional [connection string options](https://www.mongodb.com/docs/manual/reference/connection-string/#connections-connection-options), which will overwrite any options with the same name in the `uri` parameter.

<table>
<caption>uriOptions</caption>
<thead>
<tr>
<th>Option</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>appname</td>
<td><code>string</code></td>
<td><p>MongoDB 3.4+ has the ability to annotate connections with metadata provided by the connecting client. This metadata is included in the server's logs upon establishing a connection and also recorded in slow query logs when database profiling is enabled.</p>
<p>This option may be used to specify an application name, which will be included in the metadata. The value cannot exceed 128 characters in length.</p></td>
</tr>
<tr>
<td>authMechanism</td>
<td><code>string</code></td>
<td><p>The authentication mechanism that MongoDB will use to authenticate the connection. For additional details and a list of supported values, see <a href="https://www.mongodb.com/docs/manual/reference/connection-string/#urioption.authMechanism">Authentication Options</a> in the MongoDB manual.</p></td>
</tr>
<tr>
<td>authMechanismProperties</td>
<td><code>array</code></td>
<td><p>Properties for the selected authentication mechanism. For additional details and a list of supported properties, see the <a href="https://github.com/mongodb/specifications/blob/master/source/auth/auth.rst#auth-related-options">Driver Authentication Specification</a>.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>When not specified in the URI string, this option is expressed as an array of key/value pairs. The keys and values in this array should be strings.</p>
</div></td>
</tr>
<tr>
<td>authSource</td>
<td><code>string</code></td>
<td><p>The database name associated with the user's credentials. Defaults to the database component of the connection URI, or the <code>admin</code> database if both are unspecified.</p>
<p>For authentication mechanisms that delegate credential storage to other services (e.g. GSSAPI), this should be <code>"$external"</code>.</p></td>
</tr>
<tr>
<td>compressors</td>
<td><code>string</code></td>
<td><p>A prioritized, comma-delimited list of compressors that the client wants to use. Messages are only compressed if the client and server share any compressors in common, and the compressor used in each direction will depend on the individual configuration of the server or driver. See the <a href="https://github.com/mongodb/specifications/blob/master/source/compression/OP_COMPRESSED.rst#compressors">Driver Compression Specification</a> for more information.</p></td>
</tr>
<tr>
<td>connectTimeoutMS</td>
<td><code>int</code></td>
<td><p>The time in milliseconds to attempt a connection before timing out. Defaults to 10,000 milliseconds.</p></td>
</tr>
<tr>
<td>directConnection</td>
<td><code>bool</code></td>
<td><p>This option can be used to control replica set discovery behavior when only a single host is provided in the connection string. By default, providing a single member in the connection string will establish a direct connection or discover additional members depending on whether the <code>"replicaSet"</code> URI option is omitted or present, respectively. Specify <code>false</code> to force discovery to occur (if <code>"replicaSet"</code> is omitted) or specify <code>true</code> to force a direct connection (if <code>"replicaSet"</code> is present).</p></td>
</tr>
<tr>
<td>enableOverloadRetargeting</td>
<td><code>bool</code></td>
<td><p>When set to <code>true</code> it forces server selection after a <code>SystemOverloadedError</code>. Defaults to <code>false</code>.</p></td>
</tr>
<tr>
<td>heartbeatFrequencyMS</td>
<td><code>int</code></td>
<td><p>Specifies the interval in milliseconds between the driver's checks of the MongoDB topology, counted from the end of the previous check until the beginning of the next one. Defaults to 60,000 milliseconds.</p>
<p>Per the <a href="https://github.com/mongodb/specifications/blob/master/source/server-discovery-and-monitoring/server-discovery-and-monitoring.md#heartbeatfrequencyms">Server Discovery and Monitoring Specification</a>, this value cannot be less than 500 milliseconds.</p></td>
</tr>
<tr>
<td>journal</td>
<td><code>bool</code></td>
<td><p>Corresponds to the default write concern's <code>journal</code> parameter. If <code>true</code>, writes will require acknowledgement from MongoDB that the operation has been written to the journal. For details, see <code>MongoDB\Driver\WriteConcern</code>.</p></td>
</tr>
<tr>
<td>loadBalanced</td>
<td><code>bool</code></td>
<td><p>Specifies whether the driver is connecting to a MongoDB cluster through a load balancer. If <code>true</code>, the driver may only connect to a single host (specified by either the connection string or SRV lookup), the <code>"directConnection"</code> URI option cannot be <code>true</code>, and the <code>"replicaSet"</code> URI option must be omitted. Defaults to <code>false</code>.</p></td>
</tr>
<tr>
<td>localThresholdMS</td>
<td><code>int</code></td>
<td><p>The size in milliseconds of the latency window for selecting among multiple suitable MongoDB instances while resolving a read preference. Defaults to 15 milliseconds.</p></td>
</tr>
<tr>
<td>maxAdaptiveRetries</td>
<td><code>int</code></td>
<td><p>This option can be used to change the maximum number of retries when a <code>SystemOverloadedError</code> occurs. Must be a positive integer; defaults to <code>2</code>.</p></td>
</tr>
<tr>
<td>maxStalenessSeconds</td>
<td><code>int</code></td>
<td><p>Corresponds to the read preference's <code>"maxStalenessSeconds"</code>. Specifies, in seconds, how stale a secondary can be before the client stops using it for read operations. By default, there is no maximum staleness and clients will not consider a secondary’s lag when choosing where to direct a read operation. For details, see <code>MongoDB\Driver\ReadPreference</code>.</p>
<p>If specified, the max staleness must be a signed 32-bit integer greater than or equal to <code>MongoDB\Driver\ReadPreference::SMALLEST_MAX_STALENESS_SECONDS</code> (i.e. 90 seconds).</p></td>
</tr>
<tr>
<td>password</td>
<td><code>string</code></td>
<td>The password for the user being authenticated. This option is useful if the password contains special characters, which would otherwise need to be URL encoded for the connection URI.</td>
</tr>
<tr>
<td>readConcernLevel</td>
<td><code>string</code></td>
<td>Corresponds to the read concern's <code>level</code> parameter. Specifies the level of read isolation. For details, see <code>MongoDB\Driver\ReadConcern</code>.</td>
</tr>
<tr>
<td>readPreference</td>
<td><code>string</code></td>
<td><p>Corresponds to the read preference's <code>mode</code> parameter. Defaults to <code>"primary"</code>. For details, see <code>MongoDB\Driver\ReadPreference</code>.</p></td>
</tr>
<tr>
<td>readPreferenceTags</td>
<td><code>array</code></td>
<td><p>Corresponds to the read preference's <code>tagSets</code> parameter. Tag sets allow you to target read operations to specific members of a replica set. For details, see <code>MongoDB\Driver\ReadPreference</code>.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>When not specified in the URI string, this option is expressed as an array consistent with the format expected by <code>MongoDB\Driver\ReadPreference::__construct</code>.</p>
</div></td>
</tr>
<tr>
<td>replicaSet</td>
<td><code>string</code></td>
<td><p>Specifies the name of the replica set.</p></td>
</tr>
<tr>
<td>retryReads</td>
<td><code>bool</code></td>
<td><p>Specifies whether or not the driver should automatically retry certain read operations that fail due to transient network errors or replica set elections. This functionality requires MongoDB 3.6+. Defaults to <code>true</code>.</p>
<p>See the <a href="https://github.com/mongodb/specifications/blob/master/source/retryable-reads/retryable-reads.rst">Retryable Reads Specification</a> for more information.</p></td>
</tr>
<tr>
<td>retryWrites</td>
<td><code>bool</code></td>
<td><p>Specifies whether or not the driver should automatically retry certain write operations that fail due to transient network errors or replica set elections. This functionality requires MongoDB 3.6+. Defaults to <code>true</code>.</p>
<p>See <a href="https://www.mongodb.com/docs/manual/core/retryable-writes/">Retryable Writes</a> in the MongoDB manual for more information.</p></td>
</tr>
<tr>
<td>serverSelectionTimeoutMS</td>
<td><code>int</code></td>
<td><p>Specifies how long in milliseconds to block for server selection before throwing an exception. Defaults to 30,000 milliseconds.</p></td>
</tr>
<tr>
<td>serverSelectionTryOnce</td>
<td><code>bool</code></td>
<td><p>When <code>true</code>, instructs the driver to scan the MongoDB deployment exactly once after server selection fails and then either select a server or raise an error. When <code>false</code>, the driver blocks and searches for a server up to the <code>"serverSelectionTimeoutMS"</code> value. Defaults to <code>true</code>.</p></td>
</tr>
<tr>
<td>socketCheckIntervalMS</td>
<td><code>int</code></td>
<td><p>If a socket has not been used recently, the driver must check it via a <code>hello</code> command before using it for any operation. Defaults to 5,000 milliseconds.</p></td>
</tr>
<tr>
<td>socketTimeoutMS</td>
<td><code>int</code></td>
<td><p>The time in milliseconds to attempt a send or receive on a socket before timing out. Defaults to 300,000 milliseconds (i.e. five minutes).</p></td>
</tr>
<tr>
<td>srvMaxHosts</td>
<td><code>int</code></td>
<td><p>The maximum number of SRV results to randomly select when initially populating the seedlist or, during SRV polling, adding new hosts to the topology. Defaults to <code>0</code> (i.e. no maximum).</p></td>
</tr>
<tr>
<td>srvServiceName</td>
<td><code>string</code></td>
<td><p>The service name to use for SRV lookup in initial DNS seedlist discovery and SRV polling. Defaults to <code>"mongodb"</code>.</p></td>
</tr>
<tr>
<td>tls</td>
<td><code>bool</code></td>
<td><p>Initiates the connection with TLS/SSL if <code>true</code>. Defaults to <code>false</code>.</p></td>
</tr>
<tr>
<td>tlsAllowInvalidCertificates</td>
<td><code>bool</code></td>
<td><p>Specifies whether or not the driver should error when the server's TLS certificate is invalid. Defaults to <code>false</code>.</p>
<div class="warning">
<div class="title">
&#10;</div>
<p>Disabling certificate validation creates a vulnerability.</p>
</div></td>
</tr>
<tr>
<td>tlsAllowInvalidHostnames</td>
<td><code>bool</code></td>
<td><p>Specifies whether or not the driver should error when there is a mismatch between the server's hostname and the hostname specified by the TLS certificate. Defaults to <code>false</code>.</p>
<div class="warning">
<div class="title">
&#10;</div>
<p>Disabling certificate validation creates a vulnerability. Allowing invalid hostnames may expose the driver to a <a href="https://en.wikipedia.org/wiki/Man-in-the-middle_attack">man-in-the-middle attack</a>.</p>
</div></td>
</tr>
<tr>
<td>tlsCAFile</td>
<td><code>string</code></td>
<td><p>Path to file with either a single or bundle of certificate authorities to be considered trusted when making a TLS connection. The system certificate store will be used by default.</p></td>
</tr>
<tr>
<td>tlsCertificateKeyFile</td>
<td><code>string</code></td>
<td><p>Path to the client certificate file or the client private key file; in the case that they both are needed, the files should be concatenated.</p></td>
</tr>
<tr>
<td>tlsCertificateKeyFilePassword</td>
<td><code>string</code></td>
<td><p>Password to decrypt the client private key (i.e. <code>"tlsCertificateKeyFile"</code> URI option) to be used for TLS connections.</p></td>
</tr>
<tr>
<td>tlsDisableCertificateRevocationCheck</td>
<td><code>bool</code></td>
<td><p>If <code>true</code>, the driver will not attempt to check certificate revocation status (e.g. OCSP, CRL). Defaults to <code>false</code>.</p></td>
</tr>
<tr>
<td>tlsDisableOCSPEndpointCheck</td>
<td><code>bool</code></td>
<td><p>If <code>true</code>, the driver will not attempt to contact an OCSP responder endpoint if needed (i.e. an OCSP response is not stapled). Defaults to <code>false</code>.</p></td>
</tr>
<tr>
<td>tlsInsecure</td>
<td><code>bool</code></td>
<td><p>Relax TLS constraints as much as possible. Specifying <code>true</code> for this option has the same effect as specifying <code>true</code> for both the <code>"tlsAllowInvalidCertificates"</code> and <code>"tlsAllowInvalidHostnames"</code> URI options. Defaults to <code>false</code>.</p>
<div class="warning">
<div class="title">
&#10;</div>
<p>Disabling certificate validation creates a vulnerability. Allowing invalid hostnames may expose the driver to a <a href="https://en.wikipedia.org/wiki/Man-in-the-middle_attack">man-in-the-middle attack</a>.</p>
</div></td>
</tr>
<tr>
<td>username</td>
<td><code>string</code></td>
<td>The username for the user being authenticated. This option is useful if the username contains special characters, which would otherwise need to be URL encoded for the connection URI.</td>
</tr>
<tr>
<td>w</td>
<td><code>intstring</code></td>
<td><p>Corresponds to the default write concern's <code>w</code> parameter. For details, see <code>MongoDB\Driver\WriteConcern</code>.</p></td>
</tr>
<tr>
<td>wTimeoutMS</td>
<td><code>intstring</code></td>
<td><p>Corresponds to the default write concern's <code>wtimeout</code> parameter. Specifies a time limit, in milliseconds, for the write concern. For details, see <code>MongoDB\Driver\WriteConcern</code>.</p>
<p>If specified, <code>wTimeoutMS</code> must be a signed 32-bit integer greater than or equal to zero.</p></td>
</tr>
<tr>
<td>zlibCompressionLevel</td>
<td><code>int</code></td>
<td><p>Specifies the compression level to use for the zlib compressor. This option has no effect if <code>zlib</code> is not included in the <code>"compressors"</code> URI option. See the <a href="https://github.com/mongodb/specifications/blob/master/source/compression/OP_COMPRESSED.rst#zlibcompressionlevel">Driver Compression Specification</a> for more information.</p></td>
</tr>
</tbody>
</table>

`driverOptions`  
<table>
<caption>driverOptions</caption>
<thead>
<tr>
<th>Option</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>autoEncryption</td>
<td><code>array</code></td>
<td><p>Provides options to enable automatic client-side field level encryption. The list of options is described in the <a href="#mongodb-driver-manager.construct-autoencryption">table below</a>.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>Automatic encryption is an enterprise-only feature that only applies to operations on a collection. Automatic encryption is not supported for operations on a database or view, and operations that are not bypassed will result in error (see <a href="https://github.com/mongodb/specifications/blob/master/source/client-side-encryption/client-side-encryption.md#libmongocrypt-auto-encryption-allow-list">libmongocrypt: Auto Encryption Allow-List</a>). To bypass automatic encryption for all operations, set <code>bypassAutoEncryption</code> to <code>true</code>.</p>
<p>Automatic encryption requires the authenticated user to have the <a href="https://www.mongodb.com/docs/manual/reference/command/listCollections/#required-access">listCollections</a> privilege action.</p>
<p>Explicit encryption/decryption and automatic decryption is a community feature. The driver can still automatically decrypt when <code>bypassAutoEncryption</code> is <code>true</code>.</p>
</div></td>
</tr>
<tr>
<td>ca_dir</td>
<td><code>string</code></td>
<td><p>Path to a correctly hashed certificate directory. The system certificate store will be used by default.</p></td>
</tr>
<tr>
<td>crl_file</td>
<td><code>string</code></td>
<td>Path to a certificate revocation list file.</td>
</tr>
<tr>
<td>disableClientPersistence</td>
<td><code>bool</code></td>
<td><p>If <code>true</code>, this Manager will use a new libmongoc client, which will not be persisted or shared with other Manager objects. When this Manager object is freed, its client will be destroyed and any connections will be closed. Defaults to <code>false</code>.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>Disabling client persistence is not generally recommended.</p>
</div></td>
</tr>
<tr>
<td>driver</td>
<td><code>array</code></td>
<td><p>Allows a higher level library to append its own metadata to the server handshake. By default, the extension submits its own name, version, and platform (i.e. PHP version) in the handshake. Strings can be specified for the <code>"name"</code>, <code>"version"</code>, and <code>"platform"</code> keys of this array, and will be appended to the respective field(s) in the handshake document.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>Handshake information is limited to 512 bytes. The extension will truncate handshake data to fit within this 512-byte string. Higher level libraries are encouraged to keep their own metadata concise.</p>
</div></td>
</tr>
<tr>
<td>serverApi</td>
<td><code>MongoDB\Driver\ServerApi</code></td>
<td><p>This option is used to declare a server API version for the manager. If omitted, no API version is declared.</p></td>
</tr>
</tbody>
</table>

Options supported by automatic encryption through the `autoEncryption` driver option:

<table>
<caption>autoEncryption</caption>
<thead>
<tr>
<th>Option</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>schemaMap</td>
<td><code>arrayobject</code></td>
<td><p>Map of collection namespaces to a local JSON schema. This is used to configure automatic encryption. See <a href="https://www.mongodb.com/docs/manual/reference/security-client-side-automatic-json-schema/">Automatic Encryption Rules</a> in the MongoDB manual for more information. It is an error to specify a collection in both <code>schemaMap</code> and <code>encryptedFieldsMap</code>.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>Supplying a <code>schemaMap</code> provides more security than relying on JSON schemas obtained from the server. It protects against a malicious server advertising a false JSON schema, which could trick the client into sending unencrypted data that should be encrypted.</p>
</div>
<div class="note">
<div class="title">
&#10;</div>
<p>Schemas supplied in the <code>schemaMap</code> only apply to configuring automatic encryption for client side encryption. Other validation rules in the JSON schema will not be enforced by the driver and will result in an error.</p>
</div></td>
</tr>
<tr>
<td>bypassAutoEncryption</td>
<td><code>bool</code></td>
<td>If <code>true</code>, <code>mongocryptd</code> will not be spawned automatically. This is used to disable automatic encryption. Defaults to <code>false</code>.</td>
</tr>
<tr>
<td>bypassQueryAnalysis</td>
<td><code>bool</code></td>
<td><p>If <code>true</code>, automatic analysis of outgoing commands will be disabled and <code>mongocryptd</code> will not be spawned automatically. This enables the use case of explicit encryption for querying indexed fields without requiring the enterprise licensed <code>crypt_shared</code> library or <code>mongocryptd</code> process. Defaults to <code>false</code>.</p></td>
</tr>
<tr>
<td>encryptedFieldsMap</td>
<td><code>arrayobject</code></td>
<td><p>Map of collection namespaces to an <code>encryptedFields</code> document. This is used to configure queryable encryption. See <a href="https://www.mongodb.com/docs/manual/core/queryable-encryption/fundamentals/encrypt-and-query/">Field Encryption and Queryability</a> in the MongoDB manual for more information. It is an error to specify a collection in both <code>encryptedFieldsMap</code> and <code>schemaMap</code>.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>Supplying an <code>encryptedFieldsMap</code> provides more security than relying on an <code>encryptedFields</code> obtained from the server. It protects against a malicious server advertising a false <code>encryptedFields</code>.</p>
</div></td>
</tr>
<tr>
<td>extraOptions</td>
<td><code>array</code></td>
<td><p>The <code>extraOptions</code> relate to the <code>mongocryptd</code> process. The following options are supported:</p>
<code>mongocryptdURI</code> (<code>string</code>): URI to connect to an existing <code>mongocryptd</code> process. Defaults to <code>"mongodb://localhost:27020"</code>., <code>mongocryptdBypassSpawn</code> (<code>bool</code>): If <code>true</code>, prevent the driver from spawning <code>mongocryptd</code>. Defaults to <code>false</code>., <code>mongocryptdSpawnPath</code> (<code>string</code>): Absolute path to search for <code>mongocryptd</code> binary. Defaults to empty string and consults system paths., <code>mongocryptdSpawnArgs</code> (<code>array</code>): Array of string arguments to pass to <code>mongocryptd</code> when spawning. Defaults to <code>["--idleShutdownTimeoutSecs=60"]</code>., <code>cryptSharedLibPath</code> (<code>string</code>): Absolute path to <code>crypt_shared</code> shared library. Defaults to empty string and consults system paths., <code>cryptSharedLibRequired</code> (<code>bool</code>): If <code>true</code>, require the driver to load <code>crypt_shared</code>. Defaults to <code>false</code>.
<p>See the <a href="https://github.com/mongodb/specifications/blob/master/source/client-side-encryption/client-side-encryption.rst#extraoptions">Client-Side Encryption Specification</a> for more information.</p></td>
</tr>
</tbody>
</table>

> [!NOTE]
> Automatic encryption is an enterprise only feature that only applies to operations on a collection. Automatic encryption is not supported for operations on a database or view, and operations that are not bypassed will result in error. To bypass automatic encryption for all operations, set `bypassAutoEncryption=true` in `autoEncryption`. For more information on allowed operations, see the [Client-Side Encryption Specification](https://github.com/mongodb/specifications/blob/master/source/client-side-encryption/client-side-encryption.rst#libmongocrypt-auto-encryption-whitelist).

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\RuntimeException

if the

uri

format is invalid

# Changelog

<table>
<thead>
<tr>
<th>Version</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>PECL mongodb 2.0.0</td>
<td><p>The <code>"canonicalizeHostname"</code> URI option was removed. Use the <code>"CANONICALIZE_HOST_NAME"</code> property of the <code>"authMechanismProperties"</code> URI option instead.</p>
<p>The <code>"gssapiServiceName"</code> URI option was removed. Use the <code>"SERVICE_NAME"</code> property of the <code>"authMechanismProperties"</code> URI option instead.</p>
<p>The <code>"safe"</code> URI option was removed. Use the <code>"w"</code> and <code>"wTimeoutMS"</code> URI options instead.</p>
<p>The <code>"ssl"</code> URI option was removed. Use the <code>"tls"</code> URI option instead.</p>
<p>The <code>"allow_invalid_hostname"</code> driver option was removed. Use the <code>"tlsAllowInvalidHostnames"</code> URI option instead.</p>
<p>The <code>"ca_file"</code> driver option was removed. Use the <code>"tlsCAFile"</code> URI option instead.</p>
<p>The <code>"context"</code> driver option was removed. All context options were deprecated in favor of the various URI options related to TLS.</p>
<p>The <code>"pem_file"</code> driver option was removed. Use the <code>"tlsCertificateKeyFile"</code> URI option instead.</p>
<p>The <code>"pem_pwd"</code> driver option was removed. Use the <code>"tlsCertificateKeyFilePassword"</code> URI option instead.</p>
<p>The <code>"weak_cert_validation"</code> driver option was removed. Use the <code>"tlsAllowInvalidCertificates"</code> URI option instead.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.16.0</td>
<td><p>The AWS KMS provider for client-side encryption now accepts a <code>"sessionToken"</code> option, which can be used to authenticate with temporary AWS credentials.</p>
<p>Added <code>"tlsDisableOCSPEndpointCheck"</code> to the <code>"tlsOptions"</code> field of the <code>"autoEncryption"</code> driver option.</p>
<p>If an empty document is specified for the <code>"azure"</code> or <code>"gcp"</code> KMS provider, the driver will attempt to configure the provider using <a href="https://github.com/mongodb/specifications/blob/master/source/client-side-encryption/client-side-encryption.rst#automatic-credentials">Automatic Credentials</a>.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.15.0</td>
<td><p>If an empty document is specified for the <code>"aws"</code> KMS provider, the driver will attempt to configure the provider using <a href="https://github.com/mongodb/specifications/blob/master/source/client-side-encryption/client-side-encryption.rst#automatic-credentials">Automatic Credentials</a>.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.14.0</td>
<td><p>Added the <code>"bypassQueryAnalysis"</code> and <code>"encryptedFieldsMap"</code> auto encryption options. Additional options pertaining to <code>crypt_shared</code> are now supported in the <code>"extraOptions"</code> auto encryption option.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.13.0</td>
<td><p>Added the <code>"srvMaxHosts"</code> and <code>"srvServiceName"</code> URI options.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.12.0</td>
<td><p>KMIP is now supported as a KMS provider for client-side encryption and may be configured in the <code>"kmsProviders"</code> field of the <code>"autoEncryption"</code> driver option. Additionally, TLS options for KMS providers may now be configured in the <code>"tlsOptions"</code> field of the <code>"autoEncryption"</code> driver option.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.11.0</td>
<td><p>Added the <code>"loadBalanced"</code> URI option.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.10.0</td>
<td><p>Added the <code>"disableClientPersistence"</code> driver option.</p>
<p>Azure and GCP are now supported as KMS providers for client-side encryption and may be configured in the <code>"kmsProviders"</code> field of the <code>"autoEncryption"</code> driver option. Base64-encoded strings are now accepted as an alternative to <code>MongoDB\BSON\Binary</code> for options within <code>"kmsProviders"</code>.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.8.0</td>
<td><p>Added the <code>"directConnection"</code>, <code>"tlsDisableCertificateRevocationCheck"</code>, and <code>"tlsDisableOCSPEndpointCheck"</code> URI options.</p>
<p>Added the <code>"driver"</code> driver option.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.7.0</td>
<td><p>Added the <code>"autoEncryption"</code> driver option.</p>
<p>Specifying any SSL or TLS option via the <code>driverOptions</code> parameter will now implicitly enable TLS, as is done for the corresponding URI options.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.6.0</td>
<td><p>Added the <code>"retryReads"</code>, <code>"tls"</code>, <code>"tlsAllowInvalidCertificates"</code>, <code>"tlsAllowInvalidHostnames"</code>, <code>"tlsCAFile"</code>, <code>"tlsCertificateKeyFile"</code>, <code>"tlsCertificateKeyFilePassword"</code>, and <code>"tlsInsecure"</code> URI options.</p>
<p>The <code>"retryWrites"</code> URI option defaults to <code>true</code>.</p>
<p>Specifying any SSL or TLS URI option via the connection string or <code>uriOptions</code> parameter will now implicitly enable TLS unless <code>ssl</code> or <code>tls</code> is <code>false</code>. TLS is <em>not</em> implicitly enabled for any options in the <code>driverOptions</code> parameter, which is unchanged from previous versions.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.5.0</td>
<td><p><code>"wtimeoutMS"</code> is now always validated and applied to the write concern. Previously, the option was ignored if <code>"w"</code> was &lt;= 1, since the timeout only applies to replication.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.4.0</td>
<td><p>Added the <code>"compressors"</code>, <code>"retryWrites"</code>, and <code>"zlibCompressionLevel"</code> URI options.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.3.0</td>
<td><p>The <code>uriOptions</code> argument now accepts <code>"authMechanism"</code> and <code>"authMechanismProperties"</code> options. Previously, these options were only supported in the <code>uri</code> argument.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.2.0</td>
<td><p>The <code>uri</code> argument defaults to <code>"mongodb://127.0.0.1/"</code>. The default port remains <code>27017</code>.</p>
<p>Added the <code>"appname"</code> URI option.</p>
<p>Added the <code>"allow_invalid_hostname"</code>, <code>"ca_file"</code>, <code>"ca_dir"</code>, <code>"clr_file"</code>, <code>"pem_file"</code>, <code>"pem_pwd"</code>, and <code>"weak_cert_validation"</code> driver options.</p>
<p>The PHP Streams API is no longer used for socket communication. The <code>"connectTimeoutMS"</code> URI option now defaults to 10 seconds instead of <a href="#ini.default-socket-timeout">default_socket_timeout</a> in previous versions. Additionally, the extension no longer supports all <a href="#context.ssl">SSL context options</a> via the <code>"context"</code> driver option.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.1.0</td>
<td><p>The <code>uri</code> argument is optional and defaults to <code>"mongodb://localhost:27017/"</code>.</p></td>
</tr>
</tbody>
</table>

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\Manager::__construct` basic examples

</div>

Connecting to standalone MongoDB node:

```
<?php

$manager = new MongoDB\Driver\Manager("mongodb://example.com:27017");

?>

   
```

Connecting to standalone MongoDB node via a Unix domain socket. The socket path may include special characters such as slashes and should be encoded with `rawurlencode`.

```
<?php

$manager = new MongoDB\Driver\Manager("mongodb://" . rawurlencode("/tmp/mongodb-27017.sock"));

?>

   
```

Connecting to a replica set:

```
<?php

$manager = new MongoDB\Driver\Manager("mongodb://rs1.example.com,rs2.example.com/?replicaSet=myReplicaSet");

?>

   
```

Connecting to a sharded cluster (i.e. one or more mongos instances):

```
<?php

$manager = new MongoDB\Driver\Manager("mongodb://mongos1.example.com,mongos2.example.com/");

?>

   
```

Connecting to MongoDB with authentication credentials for a particular user and database:

```
<?php

$manager = new MongoDB\Driver\Manager("mongodb://myusername:mypassword@example.com/?authSource=databaseName");

?>

   
```

Connecting to MongoDB with authentication credentials for a particular user and database, where the username or password includes special characters (e.g. `@`, `:`, `%`). In the following example, the password string `myp@ss:w%rd` has been manually escaped; however, `rawurlencode` may also be used to escape URI components that may contain special characters.

```
<?php

$manager = new MongoDB\Driver\Manager("mongodb://myusername:myp%40ss%3Aw%25rd@example.com/?authSource=databaseName");

?>

   
```

Connecting to MongoDB with X509 authentication:

```
<?php

$manager = new MongoDB\Driver\Manager(
    "mongodb://example.com/?ssl=true&authMechanism=MONGODB-X509",
    [],
    [
        "pem_file" => "/path/to/client.pem",
    ]
);
?>

   
```

</div>

# See Also

Connection handling and persistence

MongoDB Connection String Format
