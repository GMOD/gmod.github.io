---
title: "ABRF2010 Workshop"
date: 2012-10-08
---

<table>
<tbody>
<tr>
<td><a href="http://www.abrf2010.org/"></a>
<p>You have your own JBrowse instance on the server:</p>
<p><a href="http://abrf2010.jbrowse.org/~profilename/">http://abrf2010.jbrowse.org/~profilename/</a></p>
<p>SSH into the ABRF jbrowse machine: abrf2010.jbrowse.org</p>
<p>User: your profile name from the morning session</p>
<p>Password: abrf_HTS</p>
<pre><code>ssh profilename@abrf2010.jbrowse.org</code></pre>
<p>Copy your GFF file from this morning to this machine:</p>
<pre><code>wget --http-user=abrf_workshop --http-password=abrf_HTS http://abrf.cgrb.oregonstate.edu/UserData/mitch/finaloutput-cashx_18887.dir/finaloutput-cashx.gff</code></pre>
<p>OR</p>
<pre><code>cp ~mitch/finaloutput-cashx.gff ~/</code></pre>
<p>Go into your JBrowse installation:</p>
<pre><code>cd public_html</code></pre>
<p>Add the GFF file to your JBrowse instance:</p>
<pre><code>bin/flatfile-to-json.pl --gff2 ~mitch/finaloutput-cashx.gff --tracklabel &quot;ABRF_Test&quot; --key &quot;ABRF Test&quot; --cssclass feature3</code></pre>
<h2>Conference Talk</h2>
<p><strong>Seeing the Forest and the Trees: Visualizing Next Generation Sequence Data</strong>, by Mitch Skinner</p>
<p>Part of the Session <em>Tools to Facilitate Management, Analysis and Visualization of 2nd Generation Sequencing Data</em></p>
<p>3:45pm - 5:00pm, Monday, March 22</p></td>
</tr>
</tbody>
</table>
