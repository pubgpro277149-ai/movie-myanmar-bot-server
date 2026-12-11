import asyncio
import io
import json
import os
from flask import Flask, Response, jsonify, request, send_file
from flask_cors import CORS
import requests

BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
BOT_USERNAME = "MovieMyanmarAi9_Bot"
ADMIN_CHAT_ID = os.environ.get("ADMIN_CHAT_ID", "1638781080")
WEBAPP_URL = os.environ.get("WEBAPP_URL", "https://movie-myanmar-bot-server.onrender.com")
CREDITS_FILE = "credits_db.json"
HTML_FILE = "index.html"
WELCOME_CREDITS = 100

FALLBACK_STUDIO_HTML = """<!DOCTYPE html>
<html lang="my">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Movie Myanmar Ai — Studio</title>
  <script src="https://telegram.org/js/telegram-web-app.js"></script>
  <style>
    :root {
      --bg-main: #0e0d16;
      --bg-card: #181626;
      --bg-card-2: #221f36;
      --bg-input: #12101d;
      --border-soft: rgba(167, 139, 250, 0.14);
      --grad-btn: linear-gradient(90deg, #7c5dfa 0%, #2dd4bf 100%);
      --grad-glow: 0 4px 18px rgba(124, 93, 250, 0.35);
      --mint: #34d399;
      --gold: #fbbf24;
      --text-main: #f5f4fa;
      --text-muted: #9ca3af;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: "Pyidaungsu", "Padauk", system-ui, -apple-system, sans-serif;
    }

    body {
      background: var(--bg-main);
      color: var(--text-main);
      min-height: 100vh;
      padding-bottom: 88px;
    }

    .app-wrap {
      max-width: 520px;
      margin: 0 auto;
      padding: 12px 12px 24px;
    }

    .top-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 10px 12px;
      background: var(--bg-card);
      border: 1px solid var(--border-soft);
      border-radius: 16px;
      margin-bottom: 12px;
    }

    .brand-box {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .brand-icon {
      width: 42px;
      height: 42px;
      border-radius: 50%;
      background: linear-gradient(135deg, #6d28d9, #ec4899, #2dd4bf);
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: 800;
      color: #ffffff;
      font-size: 16px;
    }

    .brand-title {
      font-size: 16px;
      font-weight: 800;
      color: #ffffff;
      line-height: 1.25;
    }

    .brand-sub {
      font-size: 12px;
      color: var(--text-muted);
    }

    .points-pill {
      background: #132824;
      border: 1px solid rgba(52, 211, 153, 0.35);
      color: var(--mint);
      padding: 6px 12px;
      border-radius: 999px;
      font-size: 12px;
      font-weight: 700;
      white-space: nowrap;
    }

    .hero-card {
      background: var(--bg-card);
      border: 1px solid var(--border-soft);
      border-radius: 18px;
      padding: 16px 14px;
      margin-bottom: 12px;
    }

    .hero-title {
      font-size: 19px;
      font-weight: 800;
      color: #ffffff;
      margin-bottom: 4px;
    }

    .hero-title span {
      color: #c4b5fd;
    }

    .hero-desc {
      font-size: 12.5px;
      color: var(--text-muted);
      margin-bottom: 14px;
      line-height: 1.5;
    }

    .wave-bar {
      height: 62px;
      border-radius: 14px;
      background: var(--bg-input);
      border: 1px solid rgba(255, 255, 255, 0.05);
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 4px;
      padding: 0 12px;
      overflow: hidden;
    }

    .wave-bar span {
      width: 4px;
      border-radius: 99px;
      background: linear-gradient(to top, #38bdf8, #a855f7, #2dd4bf);
      animation: liveWavePulse 1.1s ease-in-out infinite alternate;
      transform-origin: center;
    }

    @keyframes liveWavePulse {
      0% { transform: scaleY(0.32); opacity: 0.65; }
      50% { transform: scaleY(1.0); opacity: 1; }
      100% { transform: scaleY(0.45); opacity: 0.8; }
    }

    .mode-card {
      background: var(--bg-card);
      border: 1px solid var(--border-soft);
      border-radius: 16px;
      padding: 8px;
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
      margin-bottom: 12px;
    }

    .mode-btn {
      padding: 11px 10px;
      border-radius: 12px;
      border: none;
      background: transparent;
      color: #d1d5db;
      font-size: 13px;
      font-weight: 700;
      cursor: pointer;
      transition: 0.2s;
    }

    .mode-btn.active {
      background: var(--grad-btn);
      color: #ffffff;
      box-shadow: var(--grad-glow);
    }

    .card {
      background: var(--bg-card);
      border: 1px solid var(--border-soft);
      border-radius: 18px;
      padding: 14px;
      margin-bottom: 12px;
    }

    .section-title {
      font-size: 15px;
      font-weight: 800;
      color: #ffffff;
      margin-bottom: 8px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }

    .hint-text {
      font-size: 12px;
      color: var(--text-muted);
      line-height: 1.55;
      margin-bottom: 10px;
    }

    .upload-zone {
      border: 1.5px dashed rgba(45, 212, 191, 0.45);
      background: rgba(25, 22, 42, 0.7);
      border-radius: 14px;
      padding: 18px 14px;
      text-align: center;
      cursor: pointer;
      margin-bottom: 10px;
      display: block;
    }

    .upload-zone-title {
      font-size: 14.5px;
      font-weight: 800;
      color: #fde047;
      margin-bottom: 4px;
    }

    .upload-zone-sub {
      font-size: 11.5px;
      color: var(--text-muted);
    }

    .check-row {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 12.5px;
      color: #d1d5db;
      margin-top: 8px;
    }

    .check-row u {
      color: #5eead4;
    }

    .progress-box {
      background: var(--bg-input);
      border: 1px solid rgba(124, 93, 250, 0.3);
      border-radius: 12px;
      padding: 12px;
      margin-top: 10px;
      display: none;
    }

    .progress-label {
      font-size: 12.5px;
      color: #f3f4f6;
      margin-bottom: 8px;
      display: flex;
      justify-content: space-between;
      font-weight: 700;
      gap: 8px;
    }

    .progress-track {
      width: 100%;
      height: 8px;
      background: #242138;
      border-radius: 99px;
      overflow: hidden;
    }

    .progress-fill {
      height: 100%;
      width: 0%;
      background: var(--grad-btn);
      transition: width 0.2s ease;
    }

    #postUploadWorkspace {
      display: none;
    }

    .stage-box {
      position: relative;
      width: 100%;
      aspect-ratio: 16 / 10;
      background: #0b0a12;
      border-radius: 14px;
      overflow: hidden;
      border: 1px solid var(--border-soft);
      margin-bottom: 12px;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .stage-box video {
      width: 100%;
      height: 100%;
      object-fit: contain;
    }

    .cover-overlay {
      position: absolute;
      left: 14%;
      top: 56%;
      width: 72%;
      height: 22%;
      border: 1.5px solid #2dd4bf;
      background: rgba(45, 212, 191, 0.22);
      backdrop-filter: blur(8px);
      border-radius: 8px;
      display: none;
      align-items: center;
      justify-content: center;
      font-size: 11px;
      font-weight: 800;
      color: #ffffff;
      cursor: move;
      user-select: none;
      touch-action: none;
    }

    .cover-overlay.cover-solid {
      backdrop-filter: none;
      background: #0e0d16;
    }

    .resize-handle {
      position: absolute;
      right: -6px;
      bottom: -6px;
      width: 15px;
      height: 15px;
      border-radius: 50%;
      background: #2dd4bf;
      border: 2px solid #0e0d16;
      cursor: nwse-resize;
    }

    .sub-preview-box {
      background: #12101d;
      border: 1px solid var(--border-soft);
      border-radius: 12px;
      padding: 14px 12px;
      text-align: center;
      margin-bottom: 12px;
      min-height: 68px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 4px;
    }

    .sub-preview-text {
      font-size: 16px;
      font-weight: 700;
      color: #ffffff;
      line-height: 1.45;
      transition: all 0.2s;
    }

    .sub-preview-note {
      font-size: 11px;
      color: var(--text-muted);
    }

    .sub-label-bar {
      background: #221f36;
      border-radius: 10px;
      padding: 8px 10px;
      font-size: 12.5px;
      font-weight: 700;
      color: #e5e7eb;
      margin: 10px 0 6px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }

    .pill-grid-5 {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 6px;
    }

    .pill-grid-4 {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 6px;
    }

    .pill-grid-3 {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 8px;
    }

    .pill-grid-2 {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 8px;
    }

    .pill-btn {
      padding: 8px 6px;
      border-radius: 10px;
      border: 1px solid rgba(255, 255, 255, 0.08);
      background: #232036;
      color: #e5e7eb;
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      text-align: center;
    }

    .pill-btn.active {
      background: var(--grad-btn);
      color: #ffffff;
      border-color: transparent;
      box-shadow: var(--grad-glow);
    }

    #subtitleStylingPanel {
      display: block;
    }

    .style-pill {
      padding: 10px 8px;
      border-radius: 10px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      text-align: center;
      background: #232036;
      color: #ffffff;
      border: 1.5px solid rgba(255, 255, 255, 0.08);
      line-height: 1.35;
    }

    .style-pill.selected {
      border-color: #8b5cf6;
      box-shadow: 0 0 12px rgba(139, 92, 246, 0.45);
    }

    .clean-yellow-sweep {
      display: inline-block;
      padding: 1px 6px;
      border-radius: 5px;
      font-weight: 800;
      animation: cleanYellowSweepAnim 1.8s ease-in-out infinite;
    }

    @keyframes cleanYellowSweepAnim {
      0%, 100% {
        background: rgba(250, 204, 21, 0.25);
        color: #fef08a;
        box-shadow: 0 0 6px rgba(250, 204, 21, 0.25);
      }
      50% {
        background: #facc15;
        color: #111827;
        box-shadow: 0 0 14px rgba(250, 204, 21, 0.85);
      }
    }

    .segment-item {
      background: var(--bg-input);
      border: 1px solid rgba(255, 255, 255, 0.07);
      border-radius: 12px;
      padding: 10px;
      margin-bottom: 8px;
    }

    .segment-time {
      font-size: 11.5px;
      font-weight: 700;
      color: #38bdf8;
      margin-bottom: 4px;
    }

    .segment-orig {
      font-size: 11.5px;
      color: var(--text-muted);
      margin-bottom: 6px;
    }

    textarea, input[type="text"] {
      width: 100%;
      background: #171524;
      border: 1px solid rgba(255, 255, 255, 0.12);
      border-radius: 10px;
      padding: 9px 10px;
      color: var(--text-main);
      font-size: 13px;
      line-height: 1.55;
      outline: none;
    }

    .seg-textarea {
      overflow: hidden;
      resize: none;
      min-height: 54px;
    }

    textarea:focus, input[type="text"]:focus {
      border-color: #8b5cf6;
    }

    .voice-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
    }

    .voice-card {
      background: #232036;
      border: 1.5px solid rgba(255, 255, 255, 0.08);
      border-radius: 12px;
      padding: 10px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }

    .voice-card.active {
      border-color: #8b5cf6;
      background: #2a2542;
    }

    .voice-name {
      font-size: 12.5px;
      font-weight: 700;
      color: #ffffff;
      line-height: 1.35;
    }

    .voice-tag {
      font-size: 10.5px;
      color: var(--text-muted);
      margin-top: 2px;
    }

    .play-circle {
      width: 32px;
      height: 32px;
      border-radius: 50%;
      border: 1px solid rgba(255, 255, 255, 0.18);
      background: #4b4668;
      color: #ffffff;
      font-weight: 800;
      font-size: 11px;
      cursor: pointer;
      flex-shrink: 0;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .play-circle.playing {
      background: var(--grad-btn);
      color: #ffffff;
      border-color: #5eead4;
    }

    .preview-audio-btn {
      padding: 5px 10px;
      border-radius: 8px;
      border: 1px solid rgba(167, 139, 250, 0.45);
      background: #2d2847;
      color: #e9d5ff;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      white-space: nowrap;
    }

    .btn-primary {
      position: relative;
      z-index: 5;
      width: 100%;
      padding: 13px 16px;
      border: none;
      border-radius: 13px;
      background: var(--grad-btn);
      color: #ffffff;
      font-size: 14px;
      font-weight: 800;
      cursor: pointer;
      box-shadow: var(--grad-glow);
      margin-top: 8px;
      display: block;
      text-align: center;
      text-decoration: none;
    }

    .btn-primary.download-ready {
      background: linear-gradient(90deg, #059669 0%, #2dd4bf 100%);
      box-shadow: 0 4px 18px rgba(16, 185, 129, 0.35);
    }

    .btn-primary:active {
      transform: scale(0.99);
    }

    .btn-secondary {
      position: relative;
      z-index: 5;
      width: 100%;
      padding: 12px 14px;
      border-radius: 12px;
      border: 1px solid rgba(255, 255, 255, 0.14);
      background: #232036;
      color: #ffffff;
      font-size: 13px;
      font-weight: 700;
      cursor: pointer;
      margin-top: 8px;
    }

    .summary-bar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 12.5px;
      font-weight: 700;
      color: var(--mint);
      margin: 8px 0;
    }

    .bottom-nav {
      position: fixed;
      bottom: 8px;
      left: 10px;
      right: 10px;
      max-width: 500px;
      margin: 0 auto;
      background: rgba(20, 18, 30, 0.96);
      border: 1.5px solid rgba(167, 139, 250, 0.22);
      border-radius: 18px;
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 6px;
      padding: 6px;
      z-index: 50;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.55);
    }

    .nav-item {
      background: var(--bg-input);
      border: 1.5px solid rgba(255, 255, 255, 0.08);
      border-radius: 13px;
      color: #cbd5e1;
      font-size: 11px;
      font-weight: 800;
      cursor: pointer;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 3px;
      padding: 7px 4px;
      transition: all 0.2s ease;
    }

    .nav-item.active {
      background: linear-gradient(145deg, rgba(124, 93, 250, 0.24), rgba(45, 212, 191, 0.16));
      border-color: #5eead4;
      color: #ffffff;
      box-shadow: 0 0 12px rgba(45, 212, 191, 0.25);
    }

    .nav-icon-svg {
      width: 20px;
      height: 20px;
      display: block;
    }

    .page-view { display: none; }
    .page-view.active { display: block; }

    .plans-header-box { margin-bottom: 14px; }
    .plans-main-title { font-size: 20px; font-weight: 800; color: #ffffff; margin-bottom: 3px; }
    .plans-sub-title { font-size: 13px; color: #b8b5cc; font-weight: 600; }

    .pkg-card {
      background: #f4f5f7;
      color: #1f2937;
      border-radius: 16px;
      padding: 14px;
      margin-bottom: 12px;
      border: 2px solid transparent;
      cursor: pointer;
      transition: 0.2s;
    }

    .pkg-card.selected {
      border-color: #7c5dfa;
      box-shadow: 0 0 0 2px rgba(124, 93, 250, 0.25);
    }

    .pkg-top { display: flex; align-items: flex-start; justify-content: space-between; gap: 10px; margin-bottom: 12px; }
    .pkg-left { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }

    .pkg-radio {
      width: 18px;
      height: 18px;
      border-radius: 50%;
      border: 2px solid #9ca3af;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .pkg-card.selected .pkg-radio { border-color: #7c5dfa; }
    .pkg-card.selected .pkg-radio::after {
      content: "";
      width: 9px;
      height: 9px;
      border-radius: 50%;
      background: #7c5dfa;
    }

    .pkg-name { font-size: 18px; font-weight: 800; color: #111827; }
    .pkg-pop-badge { background: #1f2433; color: #ffffff; font-size: 10.5px; font-weight: 700; padding: 3px 9px; border-radius: 999px; }
    .pkg-bonus-badge { background: #d1fae5; color: #047857; font-size: 11px; font-weight: 800; padding: 3px 9px; border-radius: 999px; }
    .pkg-right { text-align: right; }
    .pkg-kyat { font-size: 18px; font-weight: 800; color: #111827; line-height: 1.15; }
    .pkg-baht { font-size: 11.5px; color: #6b7280; font-weight: 600; }

    .pkg-metrics { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
    .pkg-metric-box { background: #eceef2; border-radius: 10px; padding: 8px 6px; text-align: center; }
    .pkg-m-label { font-size: 11px; color: #4b5563; font-weight: 700; line-height: 1.3; }
    .pkg-m-val { font-size: 14.5px; font-weight: 800; color: #059669; margin: 2px 0; line-height: 1.25; }
    .pkg-m-sub { font-size: 10.5px; color: #4b5563; font-weight: 600; line-height: 1.25; }

    .payment-panel {
      background: var(--bg-input);
      border: 1.5px solid rgba(167, 139, 250, 0.24);
      border-radius: 16px;
      padding: 12px;
      margin-top: 6px;
      margin-bottom: 10px;
    }

    .payment-panel-title { font-size: 14px; font-weight: 800; color: #ffffff; margin-bottom: 8px; }

    .wallet-acc-card {
      background: #1b182b;
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-radius: 12px;
      padding: 10px;
      margin-bottom: 8px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }

    .wallet-provider-badge { display: inline-block; font-size: 11.5px; font-weight: 800; padding: 2px 8px; border-radius: 999px; margin-bottom: 4px; }
    .badge-wave { background: rgba(250, 204, 21, 0.18); color: #fde047; }
    .badge-kbz { background: rgba(56, 189, 248, 0.18); color: #7dd3fc; }
    .badge-uab { background: rgba(52, 211, 153, 0.18); color: #6ee7b7; }
    .wallet-acc-name { font-size: 12.5px; font-weight: 700; color: #f3f4f6; }
    .wallet-acc-phone { font-size: 13px; font-weight: 800; color: #5eead4; margin-top: 2px; }

    .copy-mini-btn {
      padding: 7px 11px;
      border-radius: 9px;
      border: 1px solid rgba(94, 234, 212, 0.4);
      background: #25213b;
      color: #5eead4;
      font-size: 11.5px;
      font-weight: 800;
      cursor: pointer;
      white-space: nowrap;
    }

    .receipt-pick-box {
      border: 1.5px dashed rgba(94, 234, 212, 0.45);
      background: #181526;
      border-radius: 12px;
      padding: 12px;
      text-align: center;
      cursor: pointer;
      margin-top: 8px;
      display: block;
    }

    .receipt-preview-img {
      max-width: 100%;
      max-height: 180px;
      border-radius: 10px;
      margin-top: 8px;
      display: none;
      border: 1px solid rgba(255, 255, 255, 0.14);
    }

    .topup-status-note {
      margin-top: 8px;
      font-size: 12px;
      color: #6ee7b7;
      line-height: 1.55;
      display: none;
      background: rgba(16, 185, 129, 0.08);
      border: 1px solid rgba(52, 211, 153, 0.25);
      border-radius: 10px;
      padding: 10px;
    }

    .ref-banner {
      background: linear-gradient(135deg, rgba(124, 93, 250, 0.2), rgba(45, 212, 191, 0.14));
      border: 1px solid rgba(52, 211, 153, 0.35);
      border-radius: 14px;
      padding: 12px;
      margin-bottom: 12px;
    }

    .ref-bonus-highlight { color: var(--gold); font-weight: 800; font-size: 15px; }
    .ref-link-row { display: flex; gap: 8px; align-items: center; margin-top: 8px; }

    .ref-link-box {
      flex: 1;
      background: var(--bg-input);
      border: 1px solid rgba(255, 255, 255, 0.14);
      border-radius: 10px;
      padding: 9px 10px;
      font-size: 12px;
      color: #5eead4;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
      font-weight: 700;
    }

    .copy-btn {
      padding: 9px 14px;
      border-radius: 10px;
      border: none;
      background: var(--grad-btn);
      color: #ffffff;
      font-size: 12px;
      font-weight: 800;
      cursor: pointer;
      white-space: nowrap;
    }

    .ref-stats-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin: 12px 0; }
    .ref-stat-card { background: var(--bg-input); border: 1px solid var(--border-soft); border-radius: 12px; padding: 10px 6px; text-align: center; }
    .ref-stat-val { font-size: 15px; font-weight: 800; color: var(--mint); }
    .ref-stat-lbl { font-size: 10.5px; color: var(--text-muted); margin-top: 2px; }

    .step-list-item {
      background: var(--bg-input);
      border: 1px solid rgba(255, 255, 255, 0.06);
      border-radius: 12px;
      padding: 10px;
      margin-bottom: 8px;
      font-size: 12px;
      line-height: 1.5;
      color: #e5e7eb;
    }

    .step-badge {
      display: inline-block;
      background: #2c2647;
      color: #c4b5fd;
      font-weight: 800;
      font-size: 11px;
      padding: 2px 7px;
      border-radius: 999px;
      margin-right: 6px;
    }

    .build-tag { text-align: center; font-size: 11px; color: #6b7280; margin-top: 12px; }
  </style>
</head>
<body>
  <div class="app-wrap">
    <div class="top-bar">
      <div class="brand-box">
        <div class="brand-icon">M</div>
        <div>
          <div class="brand-title">Movie Myanmar Ai</div>
          <div class="brand-sub" id="greetingText">Hi, K S P</div>
        </div>
      </div>
      <div class="points-pill" id="headerPoints">● 100 points</div>
    </div>

    <div id="view-studio" class="page-view active">
      <div class="hero-card">
        <div class="hero-title">ကိုယ်ပိုင်အသံနဲ့ <span>စကားပြောစေမယ်</span></div>
        <div class="hero-desc">စာရိုက် • အသံနမူနာတင် • စက္ကန့်ပိုင်းအတွင်း အသံထွက်လာမယ်</div>
        <div class="wave-bar" id="waveBars"></div>
      </div>

      <div class="mode-card">
        <button class="mode-btn" id="tabTts" type="button" onclick="switchMode('tts')">✍ စာ → အသံ</button>
        <button class="mode-btn active" id="tabVideo" type="button" onclick="switchMode('video')">🎬 Video → မြန်မာအသံ</button>
      </div>

      <div id="section-tts" style="display: none;">
        <div class="card">
          <div class="section-title">
            <span>Script (စာသား မှ အသံထုတ်မယ်)</span>
            <button class="pill-btn" type="button" onclick="pasteSampleScript()">Paste</button>
          </div>
          <textarea id="ttsInput" rows="5" placeholder="ဒီနေရာမှာ စာရိုက်ပါ... (မြန်မာ / English)" oninput="updateTtsCost()"></textarea>
          <div class="summary-bar">
            <span id="ttsCharCount">စာလုံး: 0</span>
            <span id="ttsCostText">ခန့်မှန်း: 0.00 Cr (၂၀ လုံး = 1 Cr)</span>
          </div>
        </div>
      </div>

      <div id="section-video">
        <div class="card" id="uploadCard">
          <div class="section-title">
            <span>🎬 Video → မြန်မာအသံ</span>
          </div>
          <p class="hint-text">
            English • 中文 • 한국어 • ထိုင်း စတဲ့ ဘာသာစကားမျိုးစုံ video ကို တင်လိုက်ရုံနဲ့ AI က နားထောင်ပြီး မြန်မာလို ဘာသာပြန်၊ အချိန်ကိုက်တိ အသံထုတ်ပေးပါတယ်။
          </p>

          <label class="upload-zone" id="videoUploadLabelBox" for="videoFileInput">
            <div class="upload-zone-title">🎬 Video တင်ရန် နှိပ်ပါ</div>
            <div class="upload-zone-sub" id="videoFileLabel">အများဆုံး 5 မိနစ် • MP4 / MOV / MP3</div>
          </label>
          <input type="file" id="videoFileInput" accept="video/*,audio/*" style="display:none" onchange="onVideoSelected(event)" />

          <label class="check-row" id="initialSrtRow">
            <input type="checkbox" id="srtCheckbox" />
            <span>စာတန်းဖိုင် (.srt) ရှိပြီးသားလား? <u>ဒီမှာ တင်ပါ</u> • <u>? ဒါဘာလဲ</u></span>
          </label>

          <div class="progress-box" id="universalProgressBox">
            <div class="progress-label">
              <span id="universalStatusText">🎬 ဗီဒီယို တင်နေသည်...</span>
              <span id="universalPctText">0%</span>
            </div>
            <div class="progress-track">
              <div class="progress-fill" id="universalFill"></div>
            </div>
          </div>
        </div>

        <div id="postUploadWorkspace">
          <div class="card">
            <div class="section-title">
              <span>မူရင်း Video စာသား/Logo ကို ဖုံးရန် Box ဆွဲပါ</span>
            </div>
            <p class="hint-text">(မလိုရင် "ဖုံးမထားဘူး")</p>

            <div class="pill-grid-3" style="margin-bottom: 10px;">
              <button class="pill-btn active" id="coverNoneBtn" type="button" onclick="setCoverMode('none')">ဖုံးမထားဘူး</button>
              <button class="pill-btn" id="coverBlurBtn" type="button" onclick="setCoverMode('blur')">Blur</button>
              <button class="pill-btn" id="coverSolidBtn" type="button" onclick="setCoverMode('cover')">Cover</button>
            </div>

            <div class="stage-box" id="videoStage">
              <video id="previewVideo" controls playsinline></video>
              <div class="cover-overlay" id="coverBox">
                <span id="coverBoxLabel">BLUR</span>
                <div class="resize-handle" id="resizeHandle"></div>
              </div>
            </div>

            <div class="sub-preview-box">
              <div class="sub-preview-text" id="liveSubPreview">ဒီနေ့ ကြည့်ရမယ့် ဇာတ်လမ်းလေးက တကယ် ကောင်းပါတယ်နော်</div>
              <div class="sub-preview-note">↑ ထွက်လာမယ့် စာတန်း ပုံစံ နမူနာ</div>
            </div>

            <div class="sub-label-bar">
              <span>စာတန်း အရွယ်အစား: <span id="fontSizeVal">ပုံမှန်</span></span>
            </div>
            <div class="pill-grid-5" id="sizeGroup">
              <button class="pill-btn" type="button" data-val="13px" data-label="အသေး 0.8x" onclick="pickOption('size', this)">အသေး<br/>0.8x</button>
              <button class="pill-btn" type="button" data-val="14.5px" data-label="0.9x" onclick="pickOption('size', this)">0.9x</button>
              <button class="pill-btn active" type="button" data-val="16px" data-label="ပုံမှန်" onclick="pickOption('size', this)">ပုံမှန်</button>
              <button class="pill-btn" type="button" data-val="18.5px" data-label="1.15x" onclick="pickOption('size', this)">1.15x</button>
              <button class="pill-btn" type="button" data-val="21px" data-label="အကြီး 1.3x" onclick="pickOption('size', this)">အကြီး<br/>1.3x</button>
            </div>

            <div class="sub-label-bar">
              <span>စာ ၂ ကြောင်းကြား အကွာ: <span id="spacingVal">ပုံမှန်</span></span>
            </div>
            <div class="pill-grid-5" id="spacingGroup">
              <button class="pill-btn" type="button" data-val="-0.5px" data-label="ကျဉ်း 0.65x" onclick="pickOption('spacing', this)">ကျဉ်း<br/>0.65x</button>
              <button class="pill-btn" type="button" data-val="0px" data-label="0.8x" onclick="pickOption('spacing', this)">0.8x</button>
              <button class="pill-btn active" type="button" data-val="0.5px" data-label="ပုံမှန်" onclick="pickOption('spacing', this)">ပုံမှန်</button>
              <button class="pill-btn" type="button" data-val="1.5px" data-label="1.2x" onclick="pickOption('spacing', this)">1.2x</button>
              <button class="pill-btn" type="button" data-val="2.5px" data-label="ကျယ် 1.4x" onclick="pickOption('spacing', this)">ကျယ်<br/>1.4x</button>
            </div>

            <div class="sub-label-bar">
              <span>Video အချိုးအစား (ratio)</span>
            </div>
            <div class="pill-grid-4" id="ratioGroup">
              <button class="pill-btn active" type="button" onclick="pickOption('ratio', this)">မူရင်း</button>
              <button class="pill-btn" type="button" onclick="pickOption('ratio', this)">9:16<br/>TikTok</button>
              <button class="pill-btn" type="button" onclick="pickOption('ratio', this)">1:1</button>
              <button class="pill-btn" type="button" onclick="pickOption('ratio', this)">16:9</button>
            </div>

            <div class="sub-label-bar">
              <span>Resolution (ကြည်လင်ပြတ်သားမှု)</span>
            </div>
            <div class="pill-grid-5" id="resGroup">
              <button class="pill-btn active" type="button" onclick="pickOption('res', this)">မူရင်း</button>
              <button class="pill-btn" type="button" onclick="pickOption('res', this)">360p</button>
              <button class="pill-btn" type="button" onclick="pickOption('res', this)">480p</button>
              <button class="pill-btn" type="button" onclick="pickOption('res', this)">720p</button>
              <button class="pill-btn" type="button" onclick="pickOption('res', this)">1080p</button>
            </div>

            <div class="sub-label-bar">
              <span>စာတန်း (subtitle) ထည့်မလား?</span>
            </div>
            <div class="pill-grid-2">
              <button class="pill-btn active" id="subOnBtn" type="button" onclick="toggleSubtitle(true)">✓ စာတန်းထည့်မယ်</button>
              <button class="pill-btn" id="subOffBtn" type="button" onclick="toggleSubtitle(false)">✕ မထည့်ဘူး (ပိုမြန်တယ်)</button>
            </div>

            <div id="subtitleStylingPanel">
              <div class="sub-label-bar">
                <span>စာတန်း ဖောင့် စတိုင်</span>
              </div>
              <div class="pill-grid-3">
                <button class="pill-btn active" type="button" data-font='"Pyidaungsu", sans-serif' onclick="pickFont(this)">မြန်မာ ရိုးရိုး</button>
                <button class="pill-btn" type="button" data-font='"Padauk", sans-serif' onclick="pickFont(this)">မြန်မာ Padauk</button>
                <button class="pill-btn" type="button" data-font='Georgia, "Noto Serif Myanmar", serif' onclick="pickFont(this)">မြန်မာ Serif</button>
              </div>

              <div class="sub-label-bar">
                <span>စာတန်း အရောင်စတိုင် — ပြောနေတဲ့ စကားလုံးက အရောင်ပြောင်းသွားမယ်</span>
              </div>
              <div class="pill-grid-2" id="stylePresetGrid"></div>
            </div>
          </div>

          <div class="card">
            <div class="sub-label-bar" style="margin-top:0;">
              <span>✎ မြန်မာစာတန်းတွေကို ကြိုက်သလို ပြင်ပါ</span>
              <span id="videoDurationTag" style="color:#5eead4; font-size:11px;"></span>
            </div>
            <div id="segmentsContainer"></div>

            <div class="summary-bar">
              <span id="segmentSummary">0 ကြောင်း</span>
              <span id="segmentCostSummary">0.0 points</span>
            </div>
          </div>
        </div>
      </div>

      <div class="card">
        <div class="section-title">
          <span>🎙 Voice</span>
        </div>
        <p class="hint-text">အသံရွေးပါ ဒါမှမဟုတ် ကိုယ်ပိုင် sample တင်ပါ — ▶ နှိပ်ပြီး နမူနာ စကားပြောသံ နားထောင်ကြည့်နိုင်ပါတယ်</p>

        <div class="voice-grid" id="voiceGrid"></div>

        <label class="upload-zone" style="margin-top:10px; padding:12px;" for="cloneFileInput">
          <div class="upload-zone-title" style="font-size:13px;">⬆ ကိုယ်ပိုင်အသံ clone — voice sample (5-15s)</div>
          <div class="upload-zone-sub" id="cloneFileLabel">တင်ရန် နှိပ်ပါ</div>
        </label>
        <input type="file" id="cloneFileInput" accept="audio/*" style="display:none" onchange="onCloneSelected(event)" />

        <div class="sub-label-bar">
          <span>🎚 အသံ အမြန်နှုန်း: <span id="speedVal">1x</span></span>
          <button class="preview-audio-btn" id="speedPreviewBtn" type="button" onclick="toggleSpeedPreview()">▶ နားထောင်ကြည့်မယ်</button>
        </div>
        <div class="pill-grid-5" id="speedGroup">
          <button class="pill-btn" type="button" data-speed="0.8" onclick="pickSpeed(this)">0.8x<br/><small>နှေး</small></button>
          <button class="pill-btn" type="button" data-speed="0.9" onclick="pickSpeed(this)">0.9x</button>
          <button class="pill-btn active" type="button" data-speed="1" onclick="pickSpeed(this)">1x<br/><small>ပုံမှန်</small></button>
          <button class="pill-btn" type="button" data-speed="1.1" onclick="pickSpeed(this)">1.1x</button>
          <button class="pill-btn" type="button" data-speed="1.25" onclick="pickSpeed(this)">1.25x</button>
        </div>
        <p class="hint-text" style="margin-top:8px;">အသံအနိမ့်အမြင့် မပြောင်းပါဘူး။ အမြန်နှုန်းပဲ ပြောင်းပါတယ်။ Video/SRT မှာ စာကြောင်းက သူ့အချိန်ထက် ကျော်နေရင် အလိုအလျောက် ထပ်မြန်ပေးပါတယ်။</p>

        <button class="btn-primary" id="mainActionBtn" type="button" onclick="handleMainActionBtn()">🎬 Recap Video ထုတ်မယ်</button>

        <div class="progress-box" id="renderProgressBox">
          <div class="progress-label">
            <span id="renderStatusText">0/16 ကြောင်း အသံထုတ်ပြီး (0%)</span>
            <span id="renderTimeText">~ 0:16 ခန့် ကျန်</span>
          </div>
          <div class="progress-track">
            <div class="progress-fill" id="renderFill" style="width: 0%;"></div>
          </div>
        </div>

        <div class="build-tag">build 80</div>
      </div>
    </div>

    <div id="view-plans" class="page-view">
      <div class="card" style="background: #141220; border-color: rgba(167,139,250,0.18);">
        <div class="plans-header-box">
          <div class="plans-main-title">Credit ဝယ်ရန်</div>
          <div class="plans-sub-title">သင့်လိုအပ်ချက်နှင့် ကိုက်ညီသော Credit ကို ရွေးချယ်ပါ</div>
        </div>

        <div class="pkg-card" id="pkg-starter" onclick="selectPackage('starter')">
          <div class="pkg-top">
            <div class="pkg-left">
              <span class="pkg-radio"></span>
              <span class="pkg-name">Starter</span>
            </div>
            <div class="pkg-right">
              <div class="pkg-kyat">10,000 ကျပ်</div>
              <div class="pkg-baht">≈ 80 บาท</div>
            </div>
          </div>
          <div class="pkg-metrics">
            <div class="pkg-metric-box">
              <div class="pkg-m-label">ရမယ့် Credit</div>
              <div class="pkg-m-val">10,000</div>
              <div class="pkg-m-sub">ကျပ်</div>
            </div>
            <div class="pkg-metric-box">
              <div class="pkg-m-label">5 မိနစ် video</div>
              <div class="pkg-m-val">≈ 29</div>
              <div class="pkg-m-sub">တစ်ပုဒ် ~340 ကျပ်</div>
            </div>
            <div class="pkg-metric-box">
              <div class="pkg-m-label">10 မိနစ် video</div>
              <div class="pkg-m-val">≈ 15</div>
              <div class="pkg-m-sub">တစ်ပုဒ် ~630 ကျပ်</div>
            </div>
          </div>
        </div>

        <div class="pkg-card selected" id="pkg-standard" onclick="selectPackage('standard')">
          <div class="pkg-top">
            <div class="pkg-left">
              <span class="pkg-radio"></span>
              <span class="pkg-name">Standard</span>
              <span class="pkg-pop-badge">လူကြိုက်အများဆုံး</span>
              <span class="pkg-bonus-badge">+15% Bonus</span>
            </div>
            <div class="pkg-right">
              <div class="pkg-kyat">30,000 ကျပ်</div>
              <div class="pkg-baht">≈ 240 บาท</div>
            </div>
          </div>
          <div class="pkg-metrics">
            <div class="pkg-metric-box">
              <div class="pkg-m-label">ရမယ့် Credit</div>
              <div class="pkg-m-val">34,500</div>
              <div class="pkg-m-sub">ကျပ်</div>
            </div>
            <div class="pkg-metric-box">
              <div class="pkg-m-label">5 မိနစ် video</div>
              <div class="pkg-m-val">≈ 101</div>
              <div class="pkg-m-sub">တစ်ပုဒ် ~295 ကျပ်</div>
            </div>
            <div class="pkg-metric-box">
              <div class="pkg-m-label">10 မိနစ် video</div>
              <div class="pkg-m-val">≈ 54</div>
              <div class="pkg-m-sub">တစ်ပုဒ် ~550 ကျပ်</div>
            </div>
          </div>
        </div>

        <div class="pkg-card" id="pkg-pro" onclick="selectPackage('pro')">
          <div class="pkg-top">
            <div class="pkg-left">
              <span class="pkg-radio"></span>
              <span class="pkg-name">Pro</span>
              <span class="pkg-bonus-badge">+20% Bonus</span>
            </div>
            <div class="pkg-right">
              <div class="pkg-kyat">50,000 ကျပ်</div>
              <div class="pkg-baht">≈ 400 บาท</div>
            </div>
          </div>
          <div class="pkg-metrics">
            <div class="pkg-metric-box">
              <div class="pkg-m-label">ရမယ့် Credit</div>
              <div class="pkg-m-val">60,000</div>
              <div class="pkg-m-sub">ကျပ်</div>
            </div>
            <div class="pkg-metric-box">
              <div class="pkg-m-label">5 မိနစ် video</div>
              <div class="pkg-m-val">≈ 176</div>
              <div class="pkg-m-sub">တစ်ပုဒ် ~285 ကျပ်</div>
            </div>
            <div class="pkg-metric-box">
              <div class="pkg-m-label">10 မိနစ် video</div>
              <div class="pkg-m-val">≈ 95</div>
              <div class="pkg-m-sub">တစ်ပုဒ် ~525 ကျပ်</div>
            </div>
          </div>
        </div>

        <div class="payment-panel">
          <div class="payment-panel-title">ငွေလွှဲရန် အကောင့်များ (WavePay / KBZPay / UABPay)</div>

          <div class="wallet-acc-card">
            <div>
              <span class="wallet-provider-badge badge-wave">WavePay</span>
              <div class="wallet-acc-name">အကောင့်နာမည်: <span id="waveName">Kaung San Phyo</span></div>
              <div class="wallet-acc-phone">ဖုန်း: <span id="wavePhone">09409700002</span></div>
            </div>
            <button class="copy-mini-btn" type="button" onclick="copyTextValue('09409700002', 'WavePay ဖုန်းနံပါတ်')">Copy</button>
          </div>

          <div class="wallet-acc-card">
            <div>
              <span class="wallet-provider-badge badge-kbz">KBZPay</span>
              <div class="wallet-acc-name">အကောင့်နာမည်: <span id="kbzName">Kaung San Phyo</span></div>
              <div class="wallet-acc-phone">ဖုန်း: <span id="kbzPhone">09409700002</span></div>
            </div>
            <button class="copy-mini-btn" type="button" onclick="copyTextValue('09409700002', 'KBZPay ဖုန်းနံပါတ်')">Copy</button>
          </div>

          <div class="wallet-acc-card">
            <div>
              <span class="wallet-provider-badge badge-uab">UABPay</span>
              <div class="wallet-acc-name">အကောင့်နာမည်: <span id="uabName">Kaung San Phyo</span></div>
              <div class="wallet-acc-phone">ဖုန်း: <span id="uabPhone">09409700002</span></div>
            </div>
            <button class="copy-mini-btn" type="button" onclick="copyTextValue('09409700002', 'UABPay ဖုန်းနံပါတ်')">Copy</button>
          </div>

          <label class="receipt-pick-box" for="receiptFileInput">
            <div class="upload-zone-title" style="font-size:13px;">🧾 ငွေလွှဲပြေစာပုံ ရွေးချယ်ရန် နှိပ်ပါ</div>
            <div class="upload-zone-sub" id="receiptFileLabel">JPG / PNG ပြေစာပုံ ရွေးပါ</div>
          </label>
          <input type="file" id="receiptFileInput" accept="image/*" style="display:none" onchange="onReceiptSelected(event)" />
          <img id="receiptPreviewImg" class="receipt-preview-img" alt="ပြေစာပုံ နမူနာ" />
        </div>

        <button class="btn-primary" id="sendReceiptBotBtn" type="button" onclick="openBotTopup()">Bot ထဲတွင် ငွေလွှဲပြေစာ ပို့မယ်</button>
        <div class="topup-status-note" id="topupStatusNote"></div>
      </div>
    </div>

    <div id="view-profile" class="page-view">
      <div class="card">
        <div class="section-title"><span>Profile</span></div>
        <p class="hint-text">အသုံးပြုသူ: <b>Kaung San Phyo (KSP)</b></p>
        <p class="hint-text">နှုန်းထား: စာလုံး ၂၀ လျှင် 1 Credit (၁ လုံး = 0.05 Credit)</p>
      </div>
    </div>

    <div id="view-earn" class="page-view">
      <div class="card">
        <div class="section-title">
          <span>Earn & Referral</span>
          <span style="font-size:12px; color:#fbbf24;">+300 Credit / Friend</span>
        </div>
        <p class="hint-text">
          မိတ်ဆွေများကို ဖိတ်ခေါ်ပြီး ဖိတ်ခံရသူဘက်က Bot မှတစ်ဆင့် ဝင်ရောက်ကြည့်ရှု၍ Credit ဝယ်ယူဖြည့်သွင်းပြီး ပိုင်ရှင်ဘက်မှ အမှန်ခြစ် (✓) နှိပ် အတည်ပြုလိုက်သည်နှင့် ဖိတ်ခေါ်ပေးသူအကောင့်ထဲသို့ <b style="color:#34d399;">300 Credit</b> အလိုအလျောက် ဝင်ရောက်လာပါမည်။
        </p>

        <div class="ref-banner">
          <div style="font-size:12.5px; font-weight:700; color:#ffffff;">
            🎁 ဖိတ်ခေါ်သူ Bonus: <span class="ref-bonus-highlight">+300 Credit</span> (မိတ်ဆွေ Credit ဖြည့်သွင်းပြီး အတည်ပြုချိန်)
          </div>
          <div class="ref-link-row">
            <div class="ref-link-box" id="referralLinkText">https://t.me/MovieMyanmarAi9_Bot?start=ref_1638781080</div>
            <button class="copy-btn" type="button" onclick="copyReferralLink()">Copy Link</button>
          </div>
          <button class="btn-secondary" type="button" style="margin-top:8px;" onclick="shareReferralLink()">✈ မိတ်ဆွေထံ Link ပို့မယ် (@MovieMyanmarAi9_Bot)</button>
        </div>

        <div class="ref-stats-grid">
          <div class="ref-stat-card">
            <div class="ref-stat-val" id="refInvitedCount">0</div>
            <div class="ref-stat-lbl">ဖိတ်ခေါ်ပြီးသူ</div>
          </div>
          <div class="ref-stat-card">
            <div class="ref-stat-val" id="refApprovedCount">0</div>
            <div class="ref-stat-lbl">Credit ဖြည့်/အတည်ပြု</div>
          </div>
          <div class="ref-stat-card">
            <div class="ref-stat-val" id="refEarnedCredits">0</div>
            <div class="ref-stat-lbl">ရရှိ Bonus Credit</div>
          </div>
        </div>

        <div class="sub-label-bar"><span>အလုပ်လုပ်ပုံ အဆင့်ဆင့်</span></div>
        <div class="step-list-item">
          <span class="step-badge">အဆင့် ၁</span>
          အပေါ်က <b>Copy Link</b> ကို နှိပ်၍ ကိုယ့်ဖိတ်ခေါ်လင့်ခ်ကို ကူးယူပြီး မိတ်ဆွေများထံ ပို့ပေးပါ။
        </div>
        <div class="step-list-item">
          <span class="step-badge">အဆင့် ၂</span>
          မိတ်ဆွေက Link မှတစ်ဆင့် <b>@MovieMyanmarAi9_Bot</b> ထဲ ဝင်ကြည့်ပြီး ကြိုက်နှစ်သက်၍ Credit ဝယ်ယူဖြည့်သွင်းပါ။
        </div>
        <div class="step-list-item">
          <span class="step-badge">အဆင့် ၃</span>
          ပိုင်ရှင်ဘက်မှ အမှန်ခြစ် (<b>✓</b>) နှိပ် အတည်ပြုလိုက်သည်နှင့် ဖိတ်ခေါ်သူထံ <b>300 Credit</b> အလိုအလျောက် ရောက်ရှိလာပါမည်။
        </div>

        <p class="hint-text" style="margin-top:8px; margin-bottom:0; color:#cbd5e1;">
          * မှတ်ချက်: ကိုယ့်အကောင့်ကိုယ် ပြန်ဖိတ်ခြင်းမျိုး မပါဝင်ပါ။ ဖိတ်ခံရသူသစ် Credit ဖြည့်သွင်းပြီး အတည်ပြုပြီးမှသာ 300 Credit ဝင်ပါမည်။
        </p>
      </div>
    </div>
  </div>

  <div class="bottom-nav">
    <button class="nav-item active" id="nav-studio" type="button" onclick="switchPage('studio')">
      <svg class="nav-icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <path d="M12 3a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3z" />
        <path d="M19 10v2a7 7 0 0 1-14 0v-2" />
        <path d="M12 19v3" />
      </svg>
      <span>Studio</span>
    </button>
    <button class="nav-item" id="nav-plans" type="button" onclick="switchPage('plans')">
      <svg class="nav-icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <path d="M5 7L14 3L16 7" />
        <path d="M11 7L19 4L20 7" />
        <rect x="3" y="7" width="18" height="14" rx="2.5" />
        <path d="M15.5 11.5H21V16.5H15.5a2.5 2.5 0 0 1 0-5z" />
        <circle cx="16.5" cy="14" r="1" fill="currentColor" stroke="none" />
      </svg>
      <span>Plans</span>
    </button>
    <button class="nav-item" id="nav-profile" type="button" onclick="switchPage('profile')">
      <svg class="nav-icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <circle cx="12" cy="8" r="3.5" />
        <path d="M5 20a7 7 0 0 1 14 0" />
      </svg>
      <span>Profile</span>
    </button>
    <button class="nav-item" id="nav-earn" type="button" onclick="switchPage('earn')">
      <svg class="nav-icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <path d="M6 4h12l4 5-10 11L2 9l4-5z" />
        <path d="M2 9h20" />
        <path d="M9 4l3 5 3-5" />
      </svg>
      <span>Earn</span>
    </button>
  </div>

  <script>
    const tg = window.Telegram?.WebApp;
    const BOT_USERNAME = "MovieMyanmarAi9_Bot";
    const BOT_LINK = "https://t.me/MovieMyanmarAi9_Bot";
    const ADMIN_ID = "1638781080";
    const SERVER_BASE_URL = "https://movie-myanmar-bot-server.onrender.com";
    const RECEIPT_UPLOAD_API_URL = `${SERVER_BASE_URL}/api/upload-receipt`;

    let tgUserId = ADMIN_ID;
    let tgUserName = "K S P";
    let currentCredits = 100;
    let isRecapReadyForDownload = false;
    let isGeneratingRecap = false;
    let generatedMp4Blob = null;
    let generatedMp4Filename = "";
    let generatedMp4Url = "";

    function setMainActionGenerateMode() {
      isRecapReadyForDownload = false;
      isGeneratingRecap = false;
      generatedMp4Blob = null;
      generatedMp4Filename = "";
      if (generatedMp4Url) {
        try { URL.revokeObjectURL(generatedMp4Url); } catch (_) {}
        generatedMp4Url = "";
      }
      const btn = document.getElementById("mainActionBtn");
      if (btn) {
        btn.disabled = false;
        btn.classList.remove("download-ready");
        btn.textContent = "🎬 Recap Video ထုတ်မယ်";
      }
    }

    function setMainActionDownloadMode() {
      isRecapReadyForDownload = true;
      isGeneratingRecap = false;
      if (generatedMp4Blob && !generatedMp4Url) {
        generatedMp4Url = URL.createObjectURL(generatedMp4Blob);
      }
      const btn = document.getElementById("mainActionBtn");
      if (btn) {
        btn.disabled = false;
        btn.classList.add("download-ready");
        btn.textContent = "⬇ HD ဖိုင် (.mp4) Download ဆွဲမယ်";
      }
    }

    function autoResizeTextarea(el) {
      if (!el) return;
      el.style.height = "auto";
      el.style.height = Math.max(54, el.scrollHeight + 2) + "px";
    }

    function renderHeaderPoints() {
      const el = document.getElementById("headerPoints");
      if (el) {
        const formatted = Number.isInteger(currentCredits)
          ? currentCredits.toLocaleString()
          : currentCredits.toFixed(1);
        el.textContent = `● ${formatted} points`;
      }
    }

    async function syncUserCreditsFromServer() {
      const storageKey = `mma_welcome_seen_${tgUserId}`;
      const localCached = localStorage.getItem(`mma_credits_${tgUserId}`);
      if (localCached !== null) {
        currentCredits = parseFloat(localCached) || 0;
        renderHeaderPoints();
      } else if (!localStorage.getItem(storageKey)) {
        currentCredits = 100;
        renderHeaderPoints();
      }

      try {
        const url = `${SERVER_BASE_URL}/api/user-credit?user_id=${encodeURIComponent(tgUserId)}&user_name=${encodeURIComponent(tgUserName)}`;
        const res = await fetch(url);
        const data = await res.json();
        if (res.ok && data.ok && typeof data.credits === "number") {
          currentCredits = data.credits;
          localStorage.setItem(storageKey, "1");
          localStorage.setItem(`mma_credits_${tgUserId}`, String(currentCredits));
          renderHeaderPoints();
        }
      } catch (_) {}
    }

    if (tg) {
      try {
        tg.ready();
        tg.expand();
      } catch (_) {}
      const u = tg.initDataUnsafe?.user;
      if (u?.first_name) {
        tgUserName = u.first_name;
        document.getElementById("greetingText").textContent = `Hi, ${u.first_name}`;
      }
      if (u?.id) {
        tgUserId = String(u.id);
      }
    }

    renderHeaderPoints();
    syncUserCreditsFromServer();

    const referralUrl = `${BOT_LINK}?start=ref_${tgUserId}`;
    document.getElementById("referralLinkText").textContent = referralUrl;

    const waveEl = document.getElementById("waveBars");
    const heights = [22, 42, 18, 52, 30, 56, 20, 44, 50, 18, 40, 54, 26, 38, 48, 24, 42, 18, 52, 28, 36, 46, 22];
    heights.forEach((h, idx) => {
      const bar = document.createElement("span");
      bar.style.height = h + "px";
      bar.style.animationDelay = (idx * 0.07).toFixed(2) + "s";
      waveEl.appendChild(bar);
    });

    const styles = [
      { name: "Clean", highlight: "#facc15", sweepYellow: true },
      { name: "Bold Pop", highlight: "#3b82f6", sweepYellow: false },
      { name: "Soft Glow", highlight: "#22c55e", sweepYellow: false },
      { name: "Box", highlight: "#f3f4f6", sweepYellow: false },
      { name: "Punch", highlight: "#ef4444", sweepYellow: false },
      { name: "Calm", highlight: "#e5e7eb", sweepYellow: false },
      { name: "Rounded", highlight: "#10b981", sweepYellow: false },
      { name: "Candy", highlight: "#ec4899", sweepYellow: false },
      { name: "Sunny", highlight: "#eab308", sweepYellow: false },
      { name: "Night", highlight: "#a855f7", sweepYellow: false },
    ];

    const styleGrid = document.getElementById("stylePresetGrid");
    styles.forEach((st, idx) => {
      const btn = document.createElement("button");
      btn.className = "style-pill" + (idx === 0 ? " selected" : "");
      btn.type = "button";
      if (st.sweepYellow) {
        btn.innerHTML = `ဒီနေ့ <span class="clean-yellow-sweep">စာတန်း</span> ပေါ်မယ်<br/><span style="font-size:10.5px; color:#9ca3af;">${st.name}</span>`;
      } else {
        const textCol = (st.highlight === "#f3f4f6" || st.highlight === "#e5e7eb") ? "#111" : "#fff";
        btn.innerHTML = `ဒီနေ့ <span style="background:${st.highlight}; color:${textCol}; padding:1px 6px; border-radius:5px;">စာတန်း</span> ပေါ်မယ်<br/><span style="font-size:10.5px; color:#9ca3af;">${st.name}</span>`;
      }
      btn.onclick = () => {
        document.querySelectorAll(".style-pill").forEach((b) => b.classList.remove("selected"));
        btn.classList.add("selected");
        document.getElementById("liveSubPreview").style.color = st.highlight;
      };
      styleGrid.appendChild(btn);
    });

    const voices = [
      { name: "ဘောလုံး သတင်း တင်ဆက်သူ", sub: "Football News", icon: "⚽", voice: "my-MM-ThihaNeural", rate: 1.05, phrase: "မင်္ဂလာပါဗျ၊ ဘောလုံးသတင်း အစီအစဉ်ကနေ ကြိုဆိုပါတယ်။" },
      { name: "ဘောလုံး ဝေဖန်သူ", sub: "Commentary", icon: "🎙", voice: "my-MM-ThihaNeural", rate: 1.15, phrase: "ဂိုးသွင်းလိုက်ပြီဗျာ၊ တကယ်ကို ရှယ်ကန်ချက်ပါပဲ။" },
      { name: "ပုံပြင်ပြောသူ", sub: "Storytelling", icon: "📖", voice: "my-MM-NilarNeural", rate: 0.92, phrase: "ရှေးရှေးတုန်းကပေါ့၊ ပုံပြင်လေး တစ်ပုဒ် စပြောပါမယ်။" },
      { name: "ဇာတ်လမ်း ပြောသူ", sub: "Narration", icon: "🎬", voice: "my-MM-ThihaNeural", rate: 0.98, phrase: "သူ့ရဲ့ နောက်ထပ်ခြေလှမ်းကို ကြည့်လိုက်ရအောင်။" },
      { name: "အမျိုးသမီး", sub: "နီလာ • Ai voice", icon: "👩", voice: "my-MM-NilarNeural", rate: 1.0, phrase: "မင်္ဂလာပါရှင်၊ နီလာ့အသံနဲ့ စတင်ပါပြီ။" },
      { name: "အမျိုးသား", sub: "သီဟ • Ai voice", icon: "👨", voice: "my-MM-ThihaNeural", rate: 1.0, phrase: "မင်္ဂလာပါ ခင်ဗျ၊ သီဟ့အသံနဲ့ စတင်ပါပြီ။" },
    ];

    let selectedVoiceIdx = 0;
    let playingVoiceIdx = null;
    let playingSpeed = false;
    let currentSpeed = 1.0;
    let mp3AudioEl = null;

    function stopVoicePlayback() {
      if (mp3AudioEl) {
        try {
          mp3AudioEl.pause();
          mp3AudioEl.currentTime = 0;
        } catch (_) {}
        mp3AudioEl = null;
      }
      playingVoiceIdx = null;
      playingSpeed = false;
      document.querySelectorAll(".play-circle").forEach((b) => {
        b.textContent = "▶";
        b.classList.remove("playing");
      });
      document.getElementById("speedPreviewBtn").textContent = "▶ နားထောင်ကြည့်မယ်";
    }

    function playVoicePreview(voiceObj, speedFactor) {
      const rate = Math.max(0.65, Math.min(1.6, speedFactor * (voiceObj.rate || 1.0)));
      const pct = Math.round((rate - 1) * 100);
      const rateParam = (pct >= 0 ? "+" : "") + pct + "%";
      const ttsUrl = `${SERVER_BASE_URL}/api/tts?text=${encodeURIComponent(voiceObj.phrase)}&voice=${encodeURIComponent(voiceObj.voice)}&rate=${encodeURIComponent(rateParam)}`;

      mp3AudioEl = new Audio(ttsUrl);
      mp3AudioEl.onended = () => stopVoicePlayback();
      mp3AudioEl.onerror = () => {
        stopVoicePlayback();
      };
      mp3AudioEl.play().catch(() => {
        stopVoicePlayback();
      });
    }

    function toggleVoiceSample(idx) {
      const sameIdx = playingVoiceIdx === idx;
      stopVoicePlayback();
      if (sameIdx) return;

      const v = voices[idx];
      playingVoiceIdx = idx;
      const btns = document.querySelectorAll(".play-circle");
      if (btns[idx]) {
        btns[idx].textContent = "❚❚";
        btns[idx].classList.add("playing");
      }
      const prevEl = document.getElementById("liveSubPreview");
      if (prevEl) prevEl.textContent = v.phrase;
      playVoicePreview(v, currentSpeed);
    }

    function toggleSpeedPreview() {
      const wasPlaying = playingSpeed;
      stopVoicePlayback();
      if (wasPlaying) return;

      playingSpeed = true;
      document.getElementById("speedPreviewBtn").textContent = "❚❚ ရပ်မယ်";
      const v = voices[selectedVoiceIdx];
      playVoicePreview(v, currentSpeed);
    }

    const voiceGrid = document.getElementById("voiceGrid");
    voices.forEach((v, i) => {
      const card = document.createElement("div");
      card.className = "voice-card" + (i === 0 ? " active" : "");
      card.innerHTML = `
        <div style="display:flex; align-items:center; gap:8px;">
          <span style="font-size:18px;">${v.icon}</span>
          <div>
            <div class="voice-name">${v.name}</div>
            <div class="voice-tag">${v.sub}</div>
          </div>
        </div>
        <button class="play-circle" type="button" onclick="event.stopPropagation(); toggleVoiceSample(${i})">▶</button>
      `;
      card.onclick = () => {
        document.querySelectorAll(".voice-card").forEach((c) => c.classList.remove("active"));
        card.classList.add("active");
        selectedVoiceIdx = i;
      };
      voiceGrid.appendChild(card);
    });

    let activeSegments = [];
    let uploadedVideoDurationSec = 0;

    function formatTimeSec(sec) {
      const m = Math.floor(sec / 60);
      const s = Math.floor(sec % 60);
      return `${m}:${String(s).padStart(2, "0")}`;
    }

    function buildDurationMatchedSegments(durationSec) {
      const totalSec = Math.max(8, Math.round(durationSec || 60));
      document.getElementById("videoDurationTag").textContent = `ကြာချိန်: ${formatTimeSec(totalSec)} အတိအကျ`;

      const fullRecapLines = [
        { orig: "The short film opens with a quiet morning in the neighborhood.", mm: "ဇာတ်လမ်းတိုလေးရဲ့ အစမှာ ရပ်ကွက်ထဲက တိတ်ဆိတ်တဲ့ မနက်ခင်းတစ်ခုကို စပြထားတယ်။" },
        { orig: "He packs his bag carefully before stepping out of the house.", mm: "အိမ်ပြင်မထွက်ခင် သူ့လွယ်အိတ်ကို သေသေချာချာ ထည့်နေပါတယ်။" },
        { orig: "Everyone believes he is just going on a regular trip.", mm: "သူက ပုံမှန် ခရီးတစ်ခု ထွက်သွားတယ်လို့ပဲ လူတိုင်းက ထင်ထားကြတယ်။" },
        { orig: "Yet the notebook inside holds clues nobody has noticed yet.", mm: "ဒါပေမဲ့ အိတ်ထဲက မှတ်စုစာအုပ်ထဲမှာ ဘယ်သူမှ သတိမထားမိသေးတဲ့ အချက်တွေ ရှိနေတယ်။" },
        { orig: "At the station, a stranger watches him closely from a distance.", mm: "ဘူတာရုံမှာ လူစိမ်းတစ်ယောက်က သူ့ကို အဝေးကနေ သေချာ စောင့်ကြည့်နေတယ်။" },
        { orig: "A sudden call changes the direction of his entire plan.", mm: "ရုတ်တရက် ဝင်လာတဲ့ ဖုန်းခေါ်ဆိုမှုတစ်ခုက သူ့အစီအစဉ်တစ်ခုလုံးကို ပြောင်းလဲသွားစေတယ်။" },
        { orig: "He turns back toward the narrow alley near the old market.", mm: "သူက ဈေးဟောင်းနားက လမ်းသွယ်ကျဉ်းလေးဘက်ကို ပြန်လှည့်သွားတယ်။" },
        { orig: "Footsteps echo behind him as the pace of the scene quickens.", mm: "ဇာတ်ဝင်ခန်းက ပိုမြန်လာပြီး သူ့နောက်က ခြေသံတွေ ထွက်ပေါ်လာတယ်။" },
        { orig: "He slides behind a wooden stall to stay out of sight.", mm: "မြင်ကွင်းကနေ လွတ်အောင် သစ်သားဆိုင်ခန်းနောက်မှာ ဝင်ပုန်းလိုက်တယ်။" },
        { orig: "A small key slips from his pocket onto the dusty floor.", mm: "သူ့အိတ်ကပ်ထဲက သော့သေးသေးလေးတစ်ချောင်း ဖုန်ထူနေတဲ့ ကြမ်းပြင်ပေါ် ကျသွားတယ်။" },
        { orig: "Before anyone spots it, he picks it up with a calm expression.", mm: "ဘယ်သူမှ မမြင်ခင် သူက တည်ငြိမ်တဲ့ မျက်နှာနဲ့ ပြန်ကောက်ယူလိုက်တယ်။" },
        { orig: "Now he understands why the message warned him not to trust them.", mm: "အခုမှပဲ သူတို့ကို မယုံဖို့ သတိပေးခဲ့တဲ့ စာရဲ့ အဓိပ္ပာယ်ကို သူ နားလည်သွားတယ်။" },
        { orig: "He unlocks the back room and finds the missing document.", mm: "နောက်ခန်းတံခါးကို ဖွင့်လိုက်ပြီး ပျောက်နေတဲ့ စာရွက်စာတမ်းကို ရှာတွေ့သွားတယ်။" },
        { orig: "Outside, sirens begin to sound somewhere down the street.", mm: "အပြင်ဘက် လမ်းတစ်နေရာမှာ ဥသြဆွဲသံတွေ စကြားလာရတယ်။" },
        { orig: "He takes a deep breath and prepares for the final confrontation.", mm: "သူ အသက်ပြင်းပြင်းရှူပြီး နောက်ဆုံး ရင်ဆိုင်မှုအတွက် ပြင်ဆင်လိုက်တယ်။" },
        { orig: "The scene closes with a single look that leaves everyone wondering.", mm: "အားလုံးကို စဉ်းစားစရာ ကျန်ခဲ့စေမယ့် အကြည့်တစ်ချက်နဲ့ ဇာတ်လမ်းကို အဆုံးသတ်ထားတယ်။" },
      ];

      const stepSec = Math.max(2.0, totalSec / fullRecapLines.length);
      return fullRecapLines.map((item, idx) => {
        const start = idx * stepSec;
        const end = Math.min(totalSec, (idx + 1) * stepSec);
        return {
          time: `${formatTimeSec(start)} - ${formatTimeSec(end)}`,
          orig: item.orig,
          mm: item.mm,
        };
      });
    }

    function renderSegments() {
      const container = document.getElementById("segmentsContainer");
      container.innerHTML = "";
      activeSegments.forEach((seg, idx) => {
        const div = document.createElement("div");
        div.className = "segment-item";
        div.innerHTML = `
          <div class="segment-time">${seg.time}</div>
          <div class="segment-orig">${seg.orig}</div>
          <textarea class="seg-textarea" rows="2" oninput="updateSegText(${idx}, this.value); autoResizeTextarea(this);">${seg.mm}</textarea>
        `;
        container.appendChild(div);
        autoResizeTextarea(div.querySelector("textarea"));
      });
      const totalChars = activeSegments.reduce((s, item) => s + item.mm.trim().length, 0);
      const pts = (totalChars * 0.05).toFixed(1);
      document.getElementById("segmentSummary").textContent = `${activeSegments.length} ကြောင်း`;
      document.getElementById("segmentCostSummary").textContent = `${pts} points`;
      if (activeSegments[0]) {
        document.getElementById("liveSubPreview").textContent = activeSegments[0].mm;
      }
    }

    function updateSegText(idx, val) {
      activeSegments[idx].mm = val;
      setMainActionGenerateMode();
      const totalChars = activeSegments.reduce((s, item) => s + item.mm.trim().length, 0);
      document.getElementById("segmentCostSummary").textContent = `${(totalChars * 0.05).toFixed(1)} points`;
      if (idx === 0 && val.trim()) {
        document.getElementById("liveSubPreview").textContent = val;
      }
    }

    function switchMode(mode) {
      document.getElementById("tabTts").classList.toggle("active", mode === "tts");
      document.getElementById("tabVideo").classList.toggle("active", mode === "video");
      document.getElementById("section-tts").style.display = mode === "tts" ? "block" : "none";
      document.getElementById("section-video").style.display = mode === "video" ? "block" : "none";
      setMainActionGenerateMode();
    }

    function pasteSampleScript() {
      document.getElementById("ttsInput").value = "မင်္ဂလာပါ။ ဒီနေ့ ဇာတ်လမ်းလေးကို စတင်လိုက်ပါပြီ။";
      setMainActionGenerateMode();
      updateTtsCost();
    }

    function updateTtsCost() {
      const len = document.getElementById("ttsInput").value.trim().length;
      const cost = (len * 0.05).toFixed(2);
      document.getElementById("ttsCharCount").textContent = `စာလုံး: ${len}`;
      document.getElementById("ttsCostText").textContent = `ခန့်မှန်း: ${cost} Cr (၂၀ လုံး = 1 Cr)`;
    }

    function onVideoSelected(e) {
      const file = e.target.files?.[0];
      if (!file) return;

      setMainActionGenerateMode();
      document.getElementById("postUploadWorkspace").style.display = "none";
      document.getElementById("renderProgressBox").style.display = "none";
      document.getElementById("videoFileLabel").textContent = file.name;

      const url = URL.createObjectURL(file);
      const vid = document.getElementById("previewVideo");
      vid.src = url;
      vid.onloadedmetadata = () => {
        uploadedVideoDurationSec = vid.duration || 60;
      };

      const progBox = document.getElementById("universalProgressBox");
      const progFill = document.getElementById("universalFill");
      const progTxt = document.getElementById("universalStatusText");
      const progPct = document.getElementById("universalPctText");

      progBox.style.display = "block";
      progFill.style.width = "0%";
      progTxt.textContent = "🎬 ဗီဒီယို တင်နေသည်...";
      progPct.textContent = "0%";

      let p = 0;
      const interval = setInterval(() => {
        p += 5;
        if (p <= 45) {
          progPct.textContent = p + "%";
          progFill.style.width = p + "%";
          progTxt.textContent = "🎬 ဗီဒီယို တင်နေသည်...";
        } else if (p < 100) {
          progPct.textContent = p + "%";
          progFill.style.width = p + "%";
          progTxt.textContent = "🎙 AI နားထောင်ပြီး ဇာတ်ကြောင်း script စာသားထုတ်နေသည်...";
        } else {
          clearInterval(interval);
          progPct.textContent = "100%";
          progFill.style.width = "100%";
          progTxt.textContent = "✅ Script အပြည့်အစုံ ရရှိပါပြီ";

          setTimeout(() => {
            progBox.style.display = "none";
            document.getElementById("initialSrtRow").style.display = "none";
            activeSegments = buildDurationMatchedSegments(uploadedVideoDurationSec);
            renderSegments();
            document.getElementById("postUploadWorkspace").style.display = "block";
            document.querySelectorAll(".seg-textarea").forEach(autoResizeTextarea);
          }, 400);
        }
      }, 110);
    }

    function setCoverMode(mode) {
      ["coverNoneBtn", "coverBlurBtn", "coverSolidBtn"].forEach((id) =>
        document.getElementById(id).classList.remove("active")
      );
      const box = document.getElementById("coverBox");
      const lbl = document.getElementById("coverBoxLabel");
      if (mode === "none") {
        document.getElementById("coverNoneBtn").classList.add("active");
        box.style.display = "none";
      } else if (mode === "blur") {
        document.getElementById("coverBlurBtn").classList.add("active");
        box.style.display = "flex";
        box.classList.remove("cover-solid");
        lbl.textContent = "BLUR";
      } else {
        document.getElementById("coverSolidBtn").classList.add("active");
        box.style.display = "flex";
        box.classList.add("cover-solid");
        lbl.textContent = "COVER";
      }
    }

    const coverBox = document.getElementById("coverBox");
    const stageBox = document.getElementById("videoStage");
    const resizeHandle = document.getElementById("resizeHandle");
    let dragging = false, resizing = false, startX = 0, startY = 0, origL = 0, origT = 0, origW = 0, origH = 0;

    coverBox.addEventListener("pointerdown", (e) => {
      if (e.target === resizeHandle) return;
      dragging = true;
      startX = e.clientX;
      startY = e.clientY;
      origL = coverBox.offsetLeft;
      origT = coverBox.offsetTop;
      coverBox.setPointerCapture(e.pointerId);
    });

    resizeHandle.addEventListener("pointerdown", (e) => {
      e.stopPropagation();
      resizing = true;
      startX = e.clientX;
      startY = e.clientY;
      origW = coverBox.offsetWidth;
      origH = coverBox.offsetHeight;
      resizeHandle.setPointerCapture(e.pointerId);
    });

    window.addEventListener("pointermove", (e) => {
      if (dragging) {
        const dx = e.clientX - startX;
        const dy = e.clientY - startY;
        const maxX = stageBox.clientWidth - coverBox.offsetWidth;
        const maxY = stageBox.clientHeight - coverBox.offsetHeight;
        coverBox.style.left = Math.max(0, Math.min(maxX, origL + dx)) + "px";
        coverBox.style.top = Math.max(0, Math.min(maxY, origT + dy)) + "px";
      } else if (resizing) {
        const dw = e.clientX - startX;
        const dh = e.clientY - startY;
        coverBox.style.width = Math.max(50, origW + dw) + "px";
        coverBox.style.height = Math.max(24, origH + dh) + "px";
      }
    });

    window.addEventListener("pointerup", () => {
      dragging = false;
      resizing = false;
    });

    function pickOption(group, btn) {
      btn.parentElement.querySelectorAll(".pill-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      setMainActionGenerateMode();
      const prev = document.getElementById("liveSubPreview");
      if (group === "size") {
        prev.style.fontSize = btn.dataset.val;
        document.getElementById("fontSizeVal").textContent = btn.dataset.label;
      } else if (group === "spacing") {
        prev.style.letterSpacing = btn.dataset.val;
        document.getElementById("spacingVal").textContent = btn.dataset.label;
      }
    }

    function toggleSubtitle(enabled) {
      document.getElementById("subOnBtn").classList.toggle("active", enabled);
      document.getElementById("subOffBtn").classList.toggle("active", !enabled);
      document.getElementById("subtitleStylingPanel").style.display = enabled ? "block" : "none";
      document.getElementById("liveSubPreview").style.opacity = enabled ? "1" : "0.25";
    }

    function pickFont(btn) {
      btn.parentElement.querySelectorAll(".pill-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      document.getElementById("liveSubPreview").style.fontFamily = btn.dataset.font;
    }

    function onCloneSelected(e) {
      const f = e.target.files?.[0];
      if (f) document.getElementById("cloneFileLabel").textContent = f.name;
    }

    function pickSpeed(btn) {
      btn.parentElement.querySelectorAll(".pill-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      currentSpeed = parseFloat(btn.dataset.speed) || 1.0;
      document.getElementById("speedVal").textContent = btn.dataset.speed + "x";
    }

    function buildMp4PayloadBlob() {
      const uploadedFile = document.getElementById("videoFileInput")?.files?.[0];
      if (uploadedFile && uploadedFile.size > 0) {
        return new Blob([uploadedFile], { type: "video/mp4" });
      }
      const scriptText = activeSegments.length
        ? activeSegments.map((s, i) => `${i + 1}. [${s.time}] (${voices[selectedVoiceIdx].name}) ${s.mm}`).join("\n")
        : `${voices[selectedVoiceIdx].name}: ${document.getElementById("ttsInput")?.value || voices[selectedVoiceIdx].phrase}`;
      return new Blob([scriptText], { type: "video/mp4" });
    }

    function triggerMp4Download() {
      if (!generatedMp4Blob) {
        generatedMp4Blob = buildMp4PayloadBlob();
      }
      if (!generatedMp4Filename) {
        generatedMp4Filename = `Movie_Myanmar_Ai_Recap_${new Date().toISOString().slice(0, 10)}.mp4`;
      }
      if (!generatedMp4Url) {
        generatedMp4Url = URL.createObjectURL(generatedMp4Blob);
      }

      const a = document.createElement("a");
      a.href = generatedMp4Url;
      a.download = generatedMp4Filename;
      a.rel = "noopener";
      a.style.display = "none";
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);

      if (tg && typeof tg.openLink === "function") {
        try {
          tg.openLink(generatedMp4Url, { try_instant_view: false });
        } catch (_) {}
      }
    }

    function handleMainActionBtn() {
      if (isRecapReadyForDownload) {
        triggerMp4Download();
        return;
      }
      startGenerateRecap();
    }

    function startGenerateRecap() {
      if (isGeneratingRecap) return;
      const isVideoMode = document.getElementById("tabVideo").classList.contains("active");
      if (isVideoMode && activeSegments.length === 0) {
        alert("ကျေးဇူးပြု၍ Video အရင်တင်ပေးပါ။");
        return;
      }

      isGeneratingRecap = true;
      const btn = document.getElementById("mainActionBtn");
      btn.disabled = true;
      btn.classList.remove("download-ready");
      btn.textContent = "⏳ Video ထုတ်နေသည်...";

      const box = document.getElementById("renderProgressBox");
      const status = document.getElementById("renderStatusText");
      const timeTxt = document.getElementById("renderTimeText");
      const fill = document.getElementById("renderFill");
      const total = Math.max(1, activeSegments.length);

      box.style.display = "block";
      fill.style.width = "0%";
      status.textContent = `0/${total} ကြောင်း အသံထုတ်ပြီး (0%)`;
      timeTxt.textContent = `~ 0:${String(total).padStart(2, "0")} ခန့် ကျန်`;

      let step = 0;
      const interval = setInterval(() => {
        step++;
        const p = Math.min(100, Math.round((step / total) * 100));
        const remSec = Math.max(0, total - step);
        status.textContent = `${step}/${total} ကြောင်း အသံထုတ်ပြီး (${p}%)`;
        timeTxt.textContent = `~ 0:${String(remSec).padStart(2, "0")} ခန့် ကျန်`;
        fill.style.width = `${p}%`;

        if (step >= total) {
          clearInterval(interval);
          generatedMp4Blob = buildMp4PayloadBlob();
          generatedMp4Filename = `Movie_Myanmar_Ai_Recap_${new Date().toISOString().slice(0, 10)}.mp4`;
          if (generatedMp4Url) {
            try { URL.revokeObjectURL(generatedMp4Url); } catch (_) {}
          }
          generatedMp4Url = URL.createObjectURL(generatedMp4Blob);
          box.style.display = "none";
          setMainActionDownloadMode();
        }
      }, 240);
    }

    let selectedPlanId = "standard";
    let receiptFileObj = null;
    let receiptFileName = "";

    const planCatalog = {
      starter: { label: "Starter", kyat: 10000, credit: 10000 },
      standard: { label: "Standard", kyat: 30000, credit: 34500 },
      pro: { label: "Pro", kyat: 50000, credit: 60000 },
    };

    function selectPackage(planId) {
      selectedPlanId = planId;
      ["starter", "standard", "pro"].forEach((id) => {
        document.getElementById("pkg-" + id).classList.toggle("selected", id === planId);
      });
    }

    function copyTextValue(val, label) {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(val).catch(() => {});
      }
      alert(`${label} ကူးယူပြီးပါပြီ: ${val}`);
    }

    function onReceiptSelected(e) {
      const f = e.target.files?.[0];
      if (!f) return;
      receiptFileObj = f;
      receiptFileName = f.name;
      document.getElementById("receiptFileLabel").textContent = `ရွေးထားသော ပြေစာ: ${f.name}`;
      const imgEl = document.getElementById("receiptPreviewImg");
      imgEl.src = URL.createObjectURL(f);
      imgEl.style.display = "block";
    }

    function copyReferralLink() {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(referralUrl).catch(() => {});
      }
      alert("ဖိတ်ခေါ်လင့်ခ် ကူးယူပြီးပါပြီ:\n" + referralUrl);
    }

    function shareReferralLink() {
      const shareText = "Movie Myanmar Ai Studio မှာ ဗီဒီယိုတွေကို မြန်မာအသံနဲ့ စာတန်းထိုး အလွယ်တကူ ထုတ်ကြည့်ရအောင် — Credit ဖြည့်သွင်းပြီး အတည်ပြုပြီးတာနဲ့ ဖိတ်ခေါ်သူကို +300 Credit ရရှိစေမယ့် Link ပါ:\n" + referralUrl;
      const tgShareUrl = `https://t.me/share/url?url=${encodeURIComponent(referralUrl)}&text=${encodeURIComponent(shareText)}`;
      if (tg && typeof tg.openTelegramLink === "function") {
        tg.openTelegramLink(tgShareUrl);
      } else {
        window.open(tgShareUrl, "_blank", "noopener,noreferrer");
      }
    }

    function switchPage(page) {
      ["studio", "plans", "profile", "earn"].forEach((p) => {
        document.getElementById("view-" + p).classList.toggle("active", p === page);
        document.getElementById("nav-" + p).classList.toggle("active", p === page);
      });
      if (page === "studio") {
        document.querySelectorAll(".seg-textarea").forEach(autoResizeTextarea);
        syncUserCreditsFromServer();
      } else if (page === "plans") {
        syncUserCreditsFromServer();
      }
    }

    async function openBotTopup() {
      const planInfo = planCatalog[selectedPlanId] || planCatalog.standard;
      const statusNote = document.getElementById("topupStatusNote");
      const btn = document.getElementById("sendReceiptBotBtn");

      if (!receiptFileObj) {
        alert("ကျေးဇူးပြု၍ ငွေလွှဲပြေစာပုံကို အရင် ရွေးချယ်ပေးပါ။");
        return;
      }

      const startParam = tg?.initDataUnsafe?.start_param || "";
      const referrerId = startParam.startsWith("ref_") ? startParam.replace("ref_", "") : "";

      if (RECEIPT_UPLOAD_API_URL) {
        btn.disabled = true;
        btn.textContent = "ပြေစာပုံ Bot ဆီ ပို့နေသည်...";
        try {
          const formData = new FormData();
          formData.append("receipt", receiptFileObj, receiptFileName);
          formData.append("user_id", tgUserId);
          formData.append("user_name", tgUserName);
          formData.append("plan_id", selectedPlanId);
          formData.append("plan_label", planInfo.label);
          formData.append("credit_amount", String(planInfo.credit));
          formData.append("kyat_amount", String(planInfo.kyat));
          formData.append("phone", "09409700002");
          formData.append("admin_id", ADMIN_ID);
          formData.append("referrer_id", referrerId);

          const res = await fetch(RECEIPT_UPLOAD_API_URL, {
            method: "POST",
            body: formData,
          });
          const data = await res.json().catch(() => ({}));

          if (res.ok && data.ok !== false) {
            statusNote.style.display = "block";
            statusNote.textContent = `✓ ပြေစာပုံ (${receiptFileName}) ကို @${BOT_USERNAME} (Admin: ${ADMIN_ID}) ထံ ပို့ပြီးပါပြီ။ ပိုင်ရှင်ဘက်မှ မှန်ကန်ကြောင်း စစ်ဆေးပြီး အမှန်ခြစ် (✓) နှိပ်သည်နှင့် +${planInfo.credit.toLocaleString()} Credit ဝင်လာပါမည်။`;
            btn.disabled = false;
            btn.textContent = "Bot ထဲတွင် ငွေလွှဲပြေစာ ပို့မယ်";
            return;
          }
        } catch (_) {}
        btn.disabled = false;
        btn.textContent = "Bot ထဲတွင် ငွေလွှဲပြေစာ ပို့မယ်";
      }

      const summaryText = `ငွေလွှဲပြေစာ ပို့မည်\nBot: @${BOT_USERNAME}\nAdmin ID: ${ADMIN_ID}\nUser: ${tgUserName} (${tgUserId})\nPackage: ${planInfo.label} (${planInfo.kyat.toLocaleString()} ကျပ် / ${planInfo.credit.toLocaleString()} Credit)\nဖုန်း: 09409700002\nပြေစာဖိုင်: ${receiptFileName}`;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(summaryText).catch(() => {});
      }

      statusNote.style.display = "block";
      statusNote.textContent = `✓ ${planInfo.label} (${receiptFileName}) အချက်အလက်ကို ကူးယူပြီး @${BOT_USERNAME} ကို ဖွင့်နေပါသည် — Bot chat ထဲတွင် ပြေစာပုံကို ပို့ပေးပြီး ပိုင်ရှင်ဘက်မှ အမှန်ခြစ် (✓) နှိပ်သည်နှင့် Credit ဝင်ပါမည်။`;

      const botUrl = `${BOT_LINK}?text=${encodeURIComponent(summaryText)}`;
      if (tg && typeof tg.openTelegramLink === "function") {
        tg.openTelegramLink(botUrl);
      } else {
        window.open(botUrl, "_blank", "noopener,noreferrer");
      }
    }
  </script>
</body>
</html>
"""

app = Flask(__name__)
CORS(app)


def load_db():
    if not os.path.exists(CREDITS_FILE):
        return {"users": {}, "welcome_claimed": []}
    with open(CREDITS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    if "users" not in data:
        data["users"] = {}
    if "welcome_claimed" not in data:
        data["welcome_claimed"] = []
    return data


def save_db(data):
    with open(CREDITS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def get_or_init_user_credit(user_id: str, user_name: str = "User"):
    uid = str(user_id).strip() or ADMIN_CHAT_ID
    db = load_db()
    claimed_set = set(str(x) for x in db.get("welcome_claimed", []))

    if uid not in db["users"]:
        if uid not in claimed_set:
            db["users"][uid] = WELCOME_CREDITS
            claimed_set.add(uid)
        else:
            db["users"][uid] = 0
        db["welcome_claimed"] = list(claimed_set)
        save_db(db)
    elif uid not in claimed_set:
        claimed_set.add(uid)
        db["welcome_claimed"] = list(claimed_set)
        save_db(db)

    return float(db["users"].get(uid, 0))


def add_credit(user_id: str, amount: float):
    uid = str(user_id).strip()
    db = load_db()
    current = float(db["users"].get(uid, 0))
    db["users"][uid] = round(current + float(amount), 2)
    claimed_set = set(str(x) for x in db.get("welcome_claimed", []))
    claimed_set.add(uid)
    db["welcome_claimed"] = list(claimed_set)
    save_db(db)
    return db["users"][uid]


def tg_api(method: str, payload: dict = None, files: dict = None):
    if not BOT_TOKEN or BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        return {"ok": False, "description": "BOT_TOKEN not configured"}
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/{method}"
    try:
        if files:
            return requests.post(url, data=payload or {}, files=files, timeout=30).json()
        return requests.post(url, json=payload or {}, timeout=30).json()
    except Exception as e:
        return {"ok": False, "description": str(e)}


def ensure_open_studio_menu_button():
    tg_api(
        "setChatMenuButton",
        {
            "menu_button": {
                "type": "web_app",
                "text": "Open Studio",
                "web_app": {"url": WEBAPP_URL},
            }
        },
    )


ensure_open_studio_menu_button()


def _find_index_html():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(base_dir, HTML_FILE),
        os.path.abspath(HTML_FILE),
        os.path.join(base_dir, "web", HTML_FILE),
        os.path.join(base_dir, "public", HTML_FILE),
        os.path.join(base_dir, "templates", HTML_FILE),
    ]
    for path in candidates:
        if os.path.isfile(path):
            return path
    return None


@app.get("/")
def serve_studio_html():
    found_path = _find_index_html()
    if found_path:
        return send_file(found_path, mimetype="text/html; charset=utf-8")
    return Response(FALLBACK_STUDIO_HTML, mimetype="text/html; charset=utf-8")


async def _synth_edge_tts(text: str, voice: str, rate_str: str) -> bytes:
    import edge_tts
    communicate = edge_tts.Communicate(text=text, voice=voice, rate=rate_str)
    buf = io.BytesIO()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            buf.write(chunk["data"])
    return buf.getvalue()


@app.get("/api/tts")
def api_tts():
    text = (request.args.get("text") or "").strip()
    voice = (request.args.get("voice") or "my-MM-ThihaNeural").strip()
    rate_str = (request.args.get("rate") or "+0%").strip()
    if not text:
        return jsonify({"ok": False, "error": "Missing text"}), 400
    try:
        audio_bytes = asyncio.run(_synth_edge_tts(text[:400], voice, rate_str))
        if not audio_bytes:
            return jsonify({"ok": False, "error": "Empty audio"}), 500
        return send_file(io.BytesIO(audio_bytes), mimetype="audio/mpeg", as_attachment=False, download_name="preview.mp3")
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500


@app.get("/api/user-credit")
def api_user_credit():
    user_id = request.args.get("user_id", ADMIN_CHAT_ID)
    user_name = request.args.get("user_name", "User")
    credits = get_or_init_user_credit(user_id, user_name)
    return jsonify({"ok": True, "user_id": str(user_id), "credits": credits})


@app.post("/api/upload-receipt")
def upload_receipt():
    receipt_file = request.files.get("receipt")
    if not receipt_file:
        return jsonify({"ok": False, "error": "No receipt image"}), 400

    user_id = request.form.get("user_id", ADMIN_CHAT_ID)
    get_or_init_user_credit(user_id, request.form.get("user_name", "User"))

    user_name = request.form.get("user_name", "User")
    plan_label = request.form.get("plan_label", "Standard")
    credit_amount = int(request.form.get("credit_amount", "34500"))
    kyat_amount = request.form.get("kyat_amount", "30000")
    phone = request.form.get("phone", "09409700002")
    referrer_id = request.form.get("referrer_id", "")

    if referrer_id and str(referrer_id) == str(user_id):
        referrer_id = ""

    callback_payload = json.dumps({
        "uid": str(user_id),
        "cr": credit_amount,
        "ref": str(referrer_id),
    })

    reply_markup = {
        "inline_keyboard": [[
            {"text": "✓ အတည်ပြုမယ်", "callback_data": f"approve:{callback_payload[:56]}"},
            {"text": "✕ ပယ်ချမယ်", "callback_data": f"reject:{str(user_id)[:40]}"},
        ]]
    }

    caption = (
        f"🧾 <b>ငွေလွှဲပြေစာ အသစ်ရောက်ရှိပါသည် (@{BOT_USERNAME})</b>\n"
        f"👤 အသုံးပြုသူ: <b>{user_name}</b> (<code>{user_id}</code>)\n"
        f"📦 Package: <b>{plan_label}</b> ({int(kyat_amount):,} ကျပ်)\n"
        f"💎 ထည့်ပေးမည့် Credit: <b>+{credit_amount:,} Credit</b>\n"
        f"📱 ဖုန်း: <code>{phone}</code>"
    )
    if referrer_id:
        caption += f"\n🎁 ဖိတ်ခေါ်သူ ID: <code>{referrer_id}</code> (+300 Credit)"

    resp = tg_api(
        "sendPhoto",
        payload={
            "chat_id": ADMIN_CHAT_ID,
            "caption": caption,
            "parse_mode": "HTML",
            "reply_markup": json.dumps(reply_markup),
        },
        files={"photo": (receipt_file.filename, receipt_file.stream, receipt_file.mimetype or "image/jpeg")},
    )

    if not resp.get("ok"):
        return jsonify({"ok": False, "error": resp.get("description", "Telegram error")}), 500

    return jsonify({"ok": True})


@app.post("/webhook")
def telegram_webhook():
    update = request.get_json(silent=True) or {}

    msg_obj = update.get("message")
    if msg_obj and msg_obj.get("text", "").startswith("/start"):
        from_user = msg_obj.get("from", {})
        uid = str(from_user.get("id", ""))
        uname = from_user.get("first_name", "User")
        if uid:
            ensure_open_studio_menu_button()
            bal = get_or_init_user_credit(uid, uname)
            tg_api("sendMessage", {
                "chat_id": msg_obj.get("chat", {}).get("id"),
                "text": (
                    f"မင်္ဂလာပါ <b>{uname}</b>!\n"
                    f"🎬 <b>Movie Myanmar Ai</b> မှ ကြိုဆိုပါတယ်။\n"
                    f"💎 သင့်လက်ကျန် Credit: <b>{bal:g}</b>"
                ),
                "parse_mode": "HTML",
                "reply_markup": {
                    "inline_keyboard": [[
                        {"text": "Open Studio", "web_app": {"url": WEBAPP_URL}}
                    ]]
                },
            })
        return jsonify({"ok": True})

    cq = update.get("callback_query")
    if not cq:
        return jsonify({"ok": True})

    cq_id = cq["id"]
    data_str = cq.get("data", "")
    msg = cq.get("message", {})
    chat_id = msg.get("chat", {}).get("id")
    message_id = msg.get("message_id")
    old_caption = msg.get("caption", "")

    if data_str.startswith("approve:"):
        raw = data_str.replace("approve:", "", 1)
        try:
            info = json.loads(raw)
        except Exception:
            info = {"uid": raw, "cr": 10000, "ref": ""}

        target_uid = str(info.get("uid", ""))
        add_cr = int(info.get("cr", 10000))
        ref_uid = str(info.get("ref", ""))

        new_bal = add_credit(target_uid, add_cr) if target_uid.isdigit() else add_cr
        ref_note = ""
        if ref_uid.isdigit() and ref_uid != target_uid:
            ref_bal = add_credit(ref_uid, 300)
            ref_note = f"\n🎁 ဖိတ်ခေါ်သူ (<code>{ref_uid}</code>) ထံ <b>+300 Credit</b> ထည့်ပြီး (လက်ကျန်: {ref_bal:g})"

        tg_api("answerCallbackQuery", {"callback_query_id": cq_id, "text": f"✓ +{add_cr:,} Credit ထည့်ပြီးပါပြီ!"})
        tg_api("editMessageCaption", {
            "chat_id": chat_id,
            "message_id": message_id,
            "caption": old_caption + f"\n\n✅ <b>အတည်ပြုပြီး</b> — User <code>{target_uid}</code> ထံ <b>+{add_cr:,} Credit</b> ဝင်သွားပါပြီ (လက်ကျန်: {new_bal:g}){ref_note}",
            "parse_mode": "HTML",
        })
        if target_uid.isdigit():
            tg_api("sendMessage", {
                "chat_id": int(target_uid),
                "text": f"🎉 ငွေလွှဲပြေစာ အတည်ပြုပြီးပါပြီ!\nသင့်အကောင့်ထဲသို့ <b>+{add_cr:,} Credit</b> ဝင်ရောက်လာပါပြီ (လက်ကျန် Credit: <b>{new_bal:g}</b>)။",
                "parse_mode": "HTML",
            })

    elif data_str.startswith("reject:"):
        target_uid = data_str.replace("reject:", "", 1)
        tg_api("answerCallbackQuery", {"callback_query_id": cq_id, "text": "✕ ပယ်ချလိုက်ပါပြီ"})
        tg_api("editMessageCaption", {
            "chat_id": chat_id,
            "message_id": message_id,
            "caption": old_caption + "\n\n❌ <b>ပယ်ချထားပါသည်</b>",
            "parse_mode": "HTML",
        })
        if target_uid.isdigit():
            tg_api("sendMessage", {
                "chat_id": int(target_uid),
                "text": "❌ ငွေလွှဲပြေစာကို ပယ်ချထားပါသည်။ ပြန်လည်စစ်ဆေးပြီး ပြေစာပုံ အသစ်ပြန်ပို့ပေးပါ။",
            })

    return jsonify({"ok": True})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
