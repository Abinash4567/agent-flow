const fs = require("fs");
const path = require("path");

const privateConfigPath = path.join(__dirname, "config_private.json");
const args = [
  "trade",
  "--config",
  "config_freqai.json",
  ...(fs.existsSync(privateConfigPath) ? ["--config", "config_private.json"] : []),
  "--strategy",
  "FreqaiCombinedEdgeStrategy",
  "--freqaimodel",
  "LightGBMRegressor",
];

module.exports = {
  apps: [
    {
      name: "freqai-trading-bot",
      script: "./.venv/bin/freqtrade",
      interpreter: "none",
      args,
      cwd: __dirname,
      autorestart: true,
      watch: false,
      max_memory_restart: "3200M",
      kill_timeout: 15000,
    },
  ],
};
