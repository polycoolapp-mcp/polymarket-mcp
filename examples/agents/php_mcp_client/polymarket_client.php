<?php
// PHP client for the Polycool Polymarket MCP server (free, no API key), on the official MCP PHP SDK.
//
//   composer require mcp/sdk guzzlehttp/guzzle
//   php polymarket_client.php "fed rate cut"
require __DIR__ . '/vendor/autoload.php';

use Mcp\Client\Client;
use Mcp\Client\Transport\HttpTransport;

$query = $argv[1] ?? 'fed rate cut';

$client = Client::builder()->setClientInfo('polymarket-php-example', '1.0.0')->build();
$client->connect(new HttpTransport('https://polycoolapp.com/mcp'));

$tools = $client->listTools()->tools;
echo count($tools) . ' tools: ' . implode(', ', array_map(fn ($t) => $t->name, $tools)) . "\n";

$result = $client->callTool('search_markets', ['q' => $query, 'limit' => 3]);
$data = $result->structuredContent ?? json_decode($result->content[0]->text, true);
foreach ($data['events'] as $event) {
    $market = $event['markets'][0];
    $odds = implode(' / ', array_map(fn ($o) => $o['name'] . ' ' . $o['probability_pct'] . '%', $market['outcomes']));
    echo "- {$event['title']} | {$market['question']}: $odds\n";
}
$client->disconnect();
