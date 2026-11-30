<!-- Source: PHP Documentation, php/doc-en, reference/sockets/functions/socket-get-option.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

socket_get_option

Gets socket options for the socket

# Description

    array socket_get_option(Socket $socket, int $level, int $option)

The `socket_get_option` function retrieves the value for the option specified by the `option` parameter for the specified `socket`.

# Parameters

`socket`  
A `Socket` instance created with `socket_create` or `socket_accept`.

`level`  
The `level` parameter specifies the protocol level at which the option resides. For example, to retrieve options at the socket level, a `level` parameter of `SOL_SOCKET` would be used. Other levels, such as `TCP`, can be used by specifying the protocol number of that level. Protocol numbers can be found by using the `getprotobyname` function.

`option`  
<table>
<caption>Available Socket Options</caption>
<thead>
<tr>
<th>Option</th>
<th>Description</th>
<th>Type</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>SO_DEBUG</code></td>
<td>Reports whether debugging information is being recorded.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_BROADCAST</code></td>
<td>Reports whether transmission of broadcast messages is supported.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_REUSEADDR</code></td>
<td>Reports whether local addresses can be reused.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_REUSEPORT</code></td>
<td>Reports whether local ports can be reused.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_KEEPALIVE</code></td>
<td>Reports whether connections are kept active with periodic transmission of messages. If the connected socket fails to respond to these messages, the connection is broken and processes writing to that socket are notified with a SIGPIPE signal.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_LINGER</code></td>
<td><p>Reports whether the <code>socket</code> lingers on <code>socket_close</code> if data is present. By default, when the socket is closed, it attempts to send all unsent data. In the case of a connection-oriented socket, <code>socket_close</code> will wait for its peer to acknowledge the data.</p>
<p>If <code>l_onoff</code> is non-zero and <code>l_linger</code> is zero, all the unsent data will be discarded and RST (reset) is sent to the peer in the case of a connection-oriented socket.</p>
<p>On the other hand, if <code>l_onoff</code> is non-zero and <code>l_linger</code> is non-zero, <code>socket_close</code> will block until all the data is sent or the time specified in <code>l_linger</code> elapses. If the socket is non-blocking, <code>socket_close</code> will fail and return an error.</p></td>
<td><code>array</code>. The array will contain two keys: <code>l_onoff</code> and <code>l_linger</code>.</td>
</tr>
<tr>
<td><code>SO_OOBINLINE</code></td>
<td>Reports whether the <code>socket</code> leaves out-of-band data inline.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_SNDBUF</code></td>
<td>Reports the size of the send buffer.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_RCVBUF</code></td>
<td>Reports the size of the receive buffer.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_ERROR</code></td>
<td>Reports information about error status and clears it.</td>
<td><code>int</code> (cannot be set by <code>socket_set_option</code>)</td>
</tr>
<tr>
<td><code>SO_TYPE</code></td>
<td>Reports the <code>socket</code> type (e.g. <code>SOCK_STREAM</code>).</td>
<td><code>int</code> (cannot be set by <code>socket_set_option</code>)</td>
</tr>
<tr>
<td><code>SO_DONTROUTE</code></td>
<td>Reports whether outgoing messages bypass the standard routing facilities.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_RCVLOWAT</code></td>
<td>Reports the minimum number of bytes to process for <code>socket</code> input operations.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_RCVTIMEO</code></td>
<td>Reports the timeout value for input operations.</td>
<td><code>array</code>. The array will contain two keys: <code>sec</code> which is the seconds part on the timeout value and <code>usec</code> which is the microsecond part of the timeout value.</td>
</tr>
<tr>
<td><code>SO_SNDTIMEO</code></td>
<td>Reports the timeout value specifying the amount of time that an output function blocks because flow control prevents data from being sent.</td>
<td><code>array</code>. The array will contain two keys: <code>sec</code> which is the seconds part on the timeout value and <code>usec</code> which is the microsecond part of the timeout value.</td>
</tr>
<tr>
<td><code>SO_SNDLOWAT</code></td>
<td>Reports the minimum number of bytes to process for <code>socket</code> output operations.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>TCP_NODELAY</code></td>
<td>Reports whether the Nagle TCP algorithm is disabled.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>MCAST_JOIN_GROUP</code></td>
<td>Joins a multicast group.</td>
<td><code>array</code> with keys <code>"group"</code>, specifying a <code>string</code> with an IPv4 or IPv6 multicast address and <code>"interface"</code>, specifying either an interface number (type <code>int</code>) or a <code>string</code> with the interface name, like <code>"eth0"</code>. <code>0</code> can be specified to indicate the interface should be selected using routing rules. (can only be used in <code>socket_set_option</code>)</td>
</tr>
<tr>
<td><code>MCAST_LEAVE_GROUP</code></td>
<td>Leaves a multicast group.</td>
<td><code>array</code>. See <code>MCAST_JOIN_GROUP</code> for more information. (can only be used in <code>socket_set_option</code>)</td>
</tr>
<tr>
<td><code>MCAST_BLOCK_SOURCE</code></td>
<td>Blocks packets arriving from a specific source to a specific multicast group, which must have been previously joined.</td>
<td><code>array</code> with the same keys as <code>MCAST_JOIN_GROUP</code>, plus one extra key, <code>source</code>, which maps to a <code>string</code> specifying an IPv4 or IPv6 address of the source to be blocked. (can only be used in <code>socket_set_option</code>)</td>
</tr>
<tr>
<td><code>MCAST_UNBLOCK_SOURCE</code></td>
<td>Unblocks (start receiving again) packets arriving from a specific source address to a specific multicast group, which must have been previously joined.</td>
<td><code>array</code> with the same format as <code>MCAST_BLOCK_SOURCE</code>. (can only be used in <code>socket_set_option</code>)</td>
</tr>
<tr>
<td><code>MCAST_JOIN_SOURCE_GROUP</code></td>
<td>Receive packets destined to a specific multicast group whose source address matches a specific value.</td>
<td><code>array</code> with the same format as <code>MCAST_BLOCK_SOURCE</code>. (can only be used in <code>socket_set_option</code>)</td>
</tr>
<tr>
<td><code>MCAST_LEAVE_SOURCE_GROUP</code></td>
<td>Stop receiving packets destined to a specific multicast group whose source address matches a specific value.</td>
<td><code>array</code> with the same format as <code>MCAST_BLOCK_SOURCE</code>. (can only be used in <code>socket_set_option</code>)</td>
</tr>
<tr>
<td><code>IP_MULTICAST_IF</code></td>
<td>The outgoing interface for IPv4 multicast packets.</td>
<td>Either <code>int</code> specifying the interface number or a <code>string</code> with an interface name, like <code>eth0</code>. The value <code>0</code> can be used to indicate the routing table is to used in the interface selection. The function <code>socket_get_option</code> returns an interface index. Note that, unlike the C API, this option does NOT take an IP address. This eliminates the interface difference between <code>IP_MULTICAST_IF</code> and <code>IPV6_MULTICAST_IF</code>.</td>
</tr>
<tr>
<td><code>IPV6_MULTICAST_IF</code></td>
<td>The outgoing interface for IPv6 multicast packets.</td>
<td>The same as <code>IP_MULTICAST_IF</code>.</td>
</tr>
<tr>
<td><code>IP_MULTICAST_LOOP</code></td>
<td>The multicast loopback policy for IPv4 packets enables or disables loopback of outgoing multicasts, which must have been previously joined. The effect differs, however, whether it applies on unixes or Windows, the former being on the receive path whereas the latter being on the send path.</td>
<td><code>int</code> (either <code>0</code> or <code>1</code>). For <code>socket_set_option</code> any value will be accepted and will be converted to a boolean following the usual PHP rules.</td>
</tr>
<tr>
<td><code>IPV6_MULTICAST_LOOP</code></td>
<td>Analogous to <code>IP_MULTICAST_LOOP</code>, but for IPv6.</td>
<td><code>int</code>. See <code>IP_MULTICAST_LOOP</code>.</td>
</tr>
<tr>
<td><code>IP_MULTICAST_TTL</code></td>
<td>The time-to-live of outgoing IPv4 multicast packets. This should be a value between 0 (don't leave the interface) and 255. The default value is 1 (only the local network is reached).</td>
<td><code>int</code> between 0 and 255.</td>
</tr>
<tr>
<td><code>IPV6_MULTICAST_HOPS</code></td>
<td>Analogous to <code>IP_MULTICAST_TTL</code>, but for IPv6 packets. The value -1 is also accepted, meaning the route default should be used.</td>
<td><code>int</code> between -1 and 255.</td>
</tr>
<tr>
<td><code>SO_MARK</code></td>
<td>Sets an identifier on the socket for packet filtering purpose on Linux.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_ACCEPTFILTER</code></td>
<td>Adds an accept filter on the listened socket (FreeBSD/NetBSD). An accept filter kernel module needs to be loaded beforehand on FreeBSD (e.g. accf_http).</td>
<td><code>string</code> name of the filter (length 15 max).</td>
</tr>
<tr>
<td><code>SO_USER_COOKIE</code></td>
<td>Sets an identifier on the socket for packet filtering purpose on FreeBSD.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_RTABLE</code></td>
<td>Sets an identifier on the socket for packet filtering purpose on OpenBSD.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_DONTTRUNC</code></td>
<td>Retain unread data.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_WANTMORE</code></td>
<td>Give a hint when more data is ready.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>TCP_DEFER_ACCEPT</code></td>
<td>Don't notify a listening socket until data is ready.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_INCOMING_CPU</code></td>
<td>Gets/Sets the cpu affinity of a socket.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_MEMINFO</code></td>
<td>Gets all the meminfo of a socket.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_BPF_EXTENSIONS</code></td>
<td>Gets the supported BPF extensions by the kernel to attach to a socket.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SO_SETFIB</code></td>
<td>Sets the route table (FIB) of a socket. (FreeBSD only)</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>SOL_FILTER</code></td>
<td>Filters attributed to a socket. (Solaris/Illumos only)</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>TCP_KEEPCNT</code></td>
<td>Sets the maximum number of keepalive probes TCP should send before dropping the connection.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>TCP_KEEPIDLE</code></td>
<td>Sets the time the connection needs to remain idle.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>TCP_KEEPINTVL</code></td>
<td>Sets the time between individual keepalive probes.</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>TCP_KEEPALIVE</code></td>
<td>Sets the time the connection needs to remain idle. (macOS only)</td>
<td><code>int</code></td>
</tr>
<tr>
<td><code>TCP_NOTSENT_LOWAT</code></td>
<td>Sets the limit number of unsent data in write queue by the socket stream. (Linux only)</td>
<td><code>int</code></td>
</tr>
</tbody>
</table>

# Return Values

Returns the value of the given option, .

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`socket_get_option` example

</div>

```
<?php
$socket = socket_create_listen(1223);

$linger = array('l_linger' => 1, 'l_onoff' => 1);
socket_set_option($socket, SOL_SOCKET, SO_LINGER, $linger);

var_dump(socket_get_option($socket, SOL_SOCKET, SO_REUSEADDR));
?>

    
```

</div>

# See Also

`socket_create_listen`, `socket_set_option`
