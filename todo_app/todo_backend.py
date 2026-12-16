from flask import Flask, request, jsonify
import psycopg2
import os
import asyncio
import nats

todo_backend = Flask(__name__)

def connect_to_db():
    conn = psycopg2.connect(
        host=os.environ['DB_HOST'],
        database= os.environ["DB_NAME"],
        user= os.environ["DB_USER"],
        password= os.environ["DB_PASSWORD"]
    )
    return conn
def mark_todo_as_done(conn, id):
    cur = conn.cursor()
    cur.execute('UPDATE Todos SET done = TRUE WHERE todo_id = %s', (id,))
    conn.commit()
def store_todo(conn, todo):
    cur = conn.cursor()
    cur.execute("INSERT INTO Todos (todo) VALUES (%s)", (todo,))
    conn.commit()
def get_todos(conn):
    cur = conn.cursor()
    cur.execute("SELECT * FROM Todos")
    conn.commit()
    results = cur.fetchall()
    '''print(results)
    print(type(results))
    print(results[0])
    print(type(results[0]))
    print(results[0][0])
    print(type(results[0][0]))'''
    todos = []
    for todo in results:
        todos.append(todo)
    return todos
async def publish_to_nats(todo):
    nc = await nats.connect("nats://my-nats.nats.svc.cluster.local:4222")
    await nc.publish("dwk-nats", todo.encode())
    await nc.flush()
    await nc.close()
@todo_backend.route('/todos/<id>', methods=['PUT'])
def mark_todo_done(id):
    print(f"id to mark as done: {id}")
    conn = connect_to_db()
    mark_todo_as_done(conn, id)
    conn.close()
    return jsonify(success = True)
@todo_backend.route('/healthz', methods=['GET'])
def healthz():
    conn = connect_to_db()
    todos = get_todos(conn)
    conn.close()
    return jsonify(success = True)
@todo_backend.route('/get-todo-list', methods=['GET'])
def get_lists():
    conn = connect_to_db()
    todos = get_todos(conn)
    conn.close()
    return jsonify(todos)

@todo_backend.route('/post-todo-item', methods=['POST'])
async def post_lists():
    conn = connect_to_db()
    todo_added = request.form['text']
    print(todo_added)
    if len(todo_added) > 140:
        print(f"Last todo was too long at {len(todo_added)} characters.")
        return jsonify(success=False)
    store_todo(conn, todo_added)
    conn.close()

    await publish_to_nats(todo_added) 

    return jsonify(success=True)

if __name__ == '__main__':
    if os.environ.get('PORT') is not None:
        print("Server started in port " + str(os.environ['PORT']))
        asyncio.run(todo_backend.run(host="0.0.0.0", port=os.environ['PORT']))
    else:
        print("Server started in port 8000")
        todo_backend.run(host="0.0.0.0", port=8000)
