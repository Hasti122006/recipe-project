const express = require('express');
const mysql = require('mysql');
const cors = require('cors');
const bodyParser = require('body-parser');

const app = express();
app.use(cors());
app.use(bodyParser.json());

// Connect to MySQL
const db = mysql.createConnection({
  host: 'localhost',
  user: 'root',
  password: '', // put your MySQL password
  database: 'recipe_db'
});

db.connect(err => {
  if(err) console.log(err);
  else console.log('MySQL Connected!');
});

// Get all recipes
app.get('/recipes', (req, res) => {
  db.query('SELECT * FROM recipes', (err, results) => {
    if(err) res.status(500).send(err);
    else res.json(results);
  });
});

// Add a recipe
app.post('/recipes', (req, res) => {
  const { name, ingredients, steps, image, cuisine, prep_time } = req.body;
  db.query(
    'INSERT INTO recipes (name, ingredients, steps, image, cuisine, prep_time) VALUES (?, ?, ?, ?, ?, ?)',
    [name, ingredients, steps, image, cuisine, prep_time],
    (err, result) => {
      if(err) res.status(500).send(err);
      else res.json({ success: true });
    }
  );
});

// Delete a recipe
app.delete('/recipes/:id', (req, res) => {
  const { id } = req.params;
  db.query('DELETE FROM recipes WHERE id = ?', [id], (err, result) => {
    if(err) res.status(500).send(err);
    else res.json({ success: true });
  });
});

// Update a recipe
app.put('/recipes/:id', (req, res) => {
  const { id } = req.params;
  const { name, ingredients, steps, image, cuisine, prep_time } = req.body;
  db.query(
    'UPDATE recipes SET name=?, ingredients=?, steps=?, image=?, cuisine=?, prep_time=? WHERE id=?',
    [name, ingredients, steps, image, cuisine, prep_time, id],
    (err, result) => {
      if(err) res.status(500).send(err);
      else res.json({ success: true });
    }
  );
});

// Start server
app.listen(5000, () => console.log('Server running on port 5000'));
